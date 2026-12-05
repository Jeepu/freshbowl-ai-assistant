"""Standalone stdio JSON-RPC 2.0 MCP Server exposing the 4 FreshBowl store tools.

External AI clients (e.g., 豆包 / Claude Desktop / Cursor) can connect to this server
using standard MCP stdio transport to query live store metrics, reviews, ingredient
freshness ledgers, and marketing/competitor snapshots.
"""

import json
import os
import sys
from typing import Any, Dict, Optional

from store_data import StoreDatabase
import tools


SERVER_INFO = {
    "name": "freshbowl-store-mcp",
    "version": "0.1.0",
}

EXPECTED_TOKEN = os.environ.get("FRESH_BOWL_STORE_TOKEN", "readonly_demo_token_fb001")


def verify_mcp_token(provided_token: Optional[str], enforce: bool = True) -> bool:
    """Verify readonly store token for MCP requests."""
    if not enforce:
        return True
    return bool(provided_token) and provided_token == EXPECTED_TOKEN


def handle_mcp_rpc(
    db: StoreDatabase,
    request: Dict[str, Any],
    provided_token: Optional[str] = None,
    enforce_auth: bool = False,
) -> Optional[Dict[str, Any]]:
    """Handle one JSON-RPC 2.0 MCP request; returns None for notifications without id."""
    rpc_id = request.get("id")
    method = request.get("method", "")
    params = request.get("params") or {}

    if enforce_auth and method in ("tools/list", "tools/call") and not verify_mcp_token(provided_token, enforce=True):
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "error": {
                "code": -32001,
                "message": "Unauthorized: invalid or missing FRESH_BOWL_STORE_TOKEN",
            },
        }

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }

    if method.startswith("notifications/"):
        return None

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "result": {
                "tools": tools.get_mcp_tool_definitions(),
            },
        }

    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments") or {}
        exec_res = tools.execute_tool(db, tool_name, arguments)
        is_error = exec_res["status"] == "error"
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(exec_res, ensure_ascii=False, indent=2),
                    }
                ],
                "isError": is_error,
            },
        }

    if rpc_id is None:
        return None

    return {
        "jsonrpc": "2.0",
        "id": rpc_id,
        "error": {
            "code": -32601,
            "message": f"Method not found: {method}",
        },
    }


def main() -> None:
    db = StoreDatabase()
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            sys.stdout.write(
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": None,
                        "error": {"code": -32700, "message": f"Parse error: {exc}"},
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
            sys.stdout.flush()
            continue

        resp = handle_mcp_rpc(db, req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
