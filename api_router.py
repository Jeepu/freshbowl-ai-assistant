"""Shared stateless/stateful HTTP & MCP request router for local server.py and Vercel api/index.py."""

from http import HTTPStatus
import os
import threading
from typing import Any, Dict, Iterator, Optional, Tuple

import agent_engine
import mcp_server
from store_data import StoreDatabase
import tools


def resolve_llm_config(
    body: Optional[Dict[str, Any]] = None,
    default_cfg: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Resolve effective LLM mode/key per request without exposing raw keys."""
    payload = body if isinstance(body, dict) else {}
    base = default_cfg if isinstance(default_cfg, dict) else {}
    server_env_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()

    override = payload.get("llm_override")
    override_dict = override if isinstance(override, dict) else {}

    override_mode = override_dict.get("mode")
    default_mode = "deepseek" if server_env_key else "local"
    base_mode = base.get("mode") or default_mode
    mode = override_mode if override_mode in ("local", "deepseek") else base_mode

    session_key = str(override_dict.get("api_key") or base.get("api_key") or "").strip()
    effective_key = session_key or server_env_key

    if session_key:
        key_source = "session"
    elif server_env_key:
        key_source = "server_env"
    else:
        key_source = "none"

    return {
        "mode": mode if mode in ("local", "deepseek") else "local",
        "api_key": effective_key,
        "has_api_key": bool(effective_key),
        "key_source": key_source,
    }


def public_llm_status(llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    """Safe LLM status payload (never includes secret API keys)."""
    return {
        "mode": llm_cfg.get("mode", "local"),
        "has_api_key": bool(llm_cfg.get("has_api_key")),
        "key_source": llm_cfg.get("key_source", "none"),
    }


def attach_llm_status(snap: Dict[str, Any], llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    snap["llm_status"] = public_llm_status(llm_cfg)
    return snap


def resolve_db(
    body: Optional[Dict[str, Any]] = None,
    shared_db: Optional[StoreDatabase] = None,
) -> Tuple[StoreDatabase, Optional[StoreDatabase]]:
    """Use per-visitor client_state when present; otherwise use shared_db (local) or fresh DB (serverless)."""
    payload = body if isinstance(body, dict) else {}
    if "client_state" in payload and payload["client_state"] is not None:
        return StoreDatabase.from_state_dict(payload["client_state"]), None
    if shared_db is not None:
        return shared_db, shared_db
    return StoreDatabase(), None


def handle_get(
    path: str,
    host_header: str,
    base_dir: str,
    shared_db: Optional[StoreDatabase] = None,
    default_cfg: Optional[Dict[str, Any]] = None,
) -> Optional[Tuple[int, Dict[str, Any]]]:
    """Handle GET /api/* routes, returning (status, json_payload) or None if static."""
    llm_cfg = resolve_llm_config({}, default_cfg=default_cfg)

    if path == "/api/state":
        db = shared_db if shared_db is not None else StoreDatabase()
        snap = attach_llm_status(db.get_snapshot(), llm_cfg)
        return HTTPStatus.OK, snap

    if path == "/api/mcp/manifest":
        is_local = (not host_header) or host_header.startswith("127.0.0.1") or host_header.startswith("localhost")
        sample_cfg: Dict[str, Any] = {
            "mcpServers": {
                "freshbowl-store": {
                    "command": "python3",
                    "args": [os.path.join(base_dir, "mcp_server.py")],
                    "env": {
                        "FRESH_BOWL_STORE_TOKEN": "readonly_demo_token_fb001",
                    },
                }
            }
        }
        if not is_local:
            sample_cfg["httpGateway"] = {
                "endpoint": f"https://{host_header}/api/mcp/rpc",
                "headers": {
                    "Authorization": "Bearer readonly_demo_token_fb001",
                },
            }
        manifest = {
            "serverInfo": mcp_server.SERVER_INFO,
            "tools": tools.get_mcp_tool_definitions(),
            "sample_client_config": sample_cfg,
        }
        return HTTPStatus.OK, manifest

    return None


def handle_post(
    path: str,
    body: Dict[str, Any],
    headers: Any,
    shared_db: Optional[StoreDatabase] = None,
    lock: Optional[threading.Lock] = None,
    default_cfg: Optional[Dict[str, Any]] = None,
    simulate_pacing: bool = True,
) -> Tuple[str, int, Any]:
    """Handle POST /api/* routes, returning ('json', status, payload) or ('sse', status, iterator)."""
    llm_cfg = resolve_llm_config(body, default_cfg=default_cfg)

    if path == "/api/settings":
        mode = body.get("mode")
        if default_cfg is not None and "client_state" not in body:
            if mode in ("local", "deepseek"):
                default_cfg["mode"] = mode
            if "api_key" in body:
                default_cfg["api_key"] = str(body["api_key"] or "").strip()
        effective = resolve_llm_config(
            {"llm_override": {"mode": mode, "api_key": body.get("api_key", "")}},
            default_cfg=default_cfg,
        )
        return "json", HTTPStatus.OK, public_llm_status(effective)

    if path == "/api/reset":
        scenario_id = str(body.get("scenario_id", "scenario_a") or "scenario_a")
        if shared_db is not None and "client_state" not in body:
            snap = shared_db.reset_all(scenario_id)
        else:
            snap = StoreDatabase().reset_all(scenario_id)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    target_db, mutating_shared = resolve_db(body, shared_db=shared_db)

    if path == "/api/scenario":
        scenario_id = str(body.get("scenario_id", "scenario_a"))
        try:
            snap = target_db.switch_scenario(scenario_id)
        except ValueError as exc:
            return "json", HTTPStatus.BAD_REQUEST, {"error": str(exc)}
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/data":
        snap = target_db.update_data(body)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/ingredient/add":
        snap = target_db.add_ingredient_batch(body)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/ingredient/replace":
        batch_id = str(body.get("batch_id", ""))
        snap = target_db.replace_batch_fresh(batch_id)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/ingredient/reorder":
        snap = target_db.reorder_ingredient_batch(
            batch_id=str(body.get("batch_id", "")),
            supplier_name=str(body.get("supplier_name", "")),
            boxes=int(body.get("boxes", 2) or 2),
            unit_price=float(body.get("unit_price", 128.0) or 128.0),
            eta=str(body.get("eta", "明早 06:30 冷链直达")),
            is_sponsored=bool(body.get("is_sponsored", False)),
        )
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/channels/import":
        platform = str(body.get("platform", ""))
        file_name = str(body.get("file_name", "") or "")
        try:
            snap = target_db.import_external_channel(platform, file_name=file_name or None)
        except ValueError as exc:
            return "json", HTTPStatus.BAD_REQUEST, {"error": str(exc)}
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/channels/toggle":
        platform = str(body.get("platform", ""))
        enabled = bool(body.get("enabled", False))
        try:
            snap = target_db.toggle_external_channel(platform, enabled)
        except ValueError as exc:
            return "json", HTTPStatus.BAD_REQUEST, {"error": str(exc)}
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/todos":
        snap = target_db.add_todo(body)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/todos/resolve":
        todo_id = str(body.get("todo_id", ""))
        snap = target_db.resolve_todo(todo_id)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/feedback":
        res = target_db.record_feedback(body)
        return "json", HTTPStatus.OK, res

    if path == "/api/memory/add":
        snap = target_db.add_memory(
            category=str(body.get("category", "经营原则")),
            content=str(body.get("content", "")),
            source=str(body.get("source", "主理人手动添加")),
        )
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/memory/toggle":
        snap = target_db.toggle_memory(str(body.get("id", "")), bool(body.get("enabled", True)))
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/memory/delete":
        snap = target_db.delete_memory(str(body.get("id", "")))
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/memory/policy":
        snap = target_db.update_memory_policy(str(body.get("key", "")), bool(body.get("value", True)))
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/history/save":
        snap = target_db.append_chat_history(body)
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/history/pin":
        snap = target_db.toggle_history_pin(str(body.get("id", "")))
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/history/folder":
        snap = target_db.move_history_folder(str(body.get("id", "")), str(body.get("folder", "品控口碑")))
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/reviews/ai-reply":
        review_id = str(body.get("review_id", ""))
        try:
            draft = agent_engine.generate_review_reply(target_db, review_id, llm_config=llm_cfg)
        except ValueError as exc:
            return "json", HTTPStatus.BAD_REQUEST, {"error": str(exc)}
        return "json", HTTPStatus.OK, draft

    if path == "/api/reviews/reply":
        review_id = str(body.get("review_id", ""))
        reply_text = str(body.get("reply_text", ""))
        reply_source = str(body.get("reply_source", "人工回复"))
        try:
            snap = target_db.save_review_reply(review_id, reply_text, reply_source=reply_source)
        except ValueError as exc:
            return "json", HTTPStatus.BAD_REQUEST, {"error": str(exc)}
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/actions/execute":
        snap = target_db.execute_action(
            action_id=str(body.get("action_id", "")),
            action_type=str(body.get("action_type", "")),
            title=str(body.get("title", "")),
        )
        return "json", HTTPStatus.OK, attach_llm_status(snap, llm_cfg)

    if path == "/api/chat":
        user_message = str(body.get("message", "") or "").strip()
        if not user_message:
            return "json", HTTPStatus.BAD_REQUEST, {"error": "message 不能为空"}
        result = agent_engine.run_5_node_pipeline(
            target_db,
            user_message=user_message,
            history=body.get("history") or [],
            clarification_count=int(body.get("clarification_count", 0) or 0),
            llm_config=llm_cfg,
        )
        return "json", HTTPStatus.OK, result

    if path == "/api/chat/stream":
        user_message = str(body.get("message", "") or "").strip()
        if not user_message:
            return "json", HTTPStatus.BAD_REQUEST, {"error": "message 不能为空"}
        stream_lock = lock if mutating_shared is not None else None
        stream_iter: Iterator[Tuple[str, Dict[str, Any]]] = agent_engine.stream_5_node_pipeline(
            target_db,
            user_message=user_message,
            history=body.get("history") or [],
            clarification_count=int(body.get("clarification_count", 0) or 0),
            llm_config=llm_cfg,
            lock=stream_lock,
            simulate_pacing=simulate_pacing,
        )
        return "sse", HTTPStatus.OK, stream_iter

    if path == "/api/mcp/rpc":
        auth_header = headers.get("Authorization", "") if headers else ""
        token = auth_header[7:].strip() if auth_header.startswith("Bearer ") else str(body.get("_token", ""))
        cs = body.get("_client_state")
        if cs is None and "client_state" in body:
            cs = body.get("client_state")
        mcp_db = StoreDatabase.from_state_dict(cs) if cs is not None else target_db
        rpc_resp = mcp_server.handle_mcp_rpc(
            mcp_db,
            body,
            provided_token=token,
            enforce_auth=True,
        )
        status = (
            HTTPStatus.UNAUTHORIZED
            if (rpc_resp and rpc_resp.get("error", {}).get("code") == -32001)
            else HTTPStatus.OK
        )
        return "json", status, (rpc_resp or {"ok": True})

    return "json", HTTPStatus.NOT_FOUND, {"error": f"Not found: {path}"}
