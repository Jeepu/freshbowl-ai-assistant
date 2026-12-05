"""Vercel Python Serverless Function entry point (stateless per-visitor isolated API)."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler
import json
import os
import sys
from typing import Any, Dict
from urllib.parse import parse_qs, urlparse


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import api_router  # noqa: E402


def _extract_route(raw_path: str) -> str:
    parsed = urlparse(raw_path)
    qs = parse_qs(parsed.query)
    route = (qs.get("__route") or [parsed.path])[0]
    if not route.startswith("/"):
        route = "/" + route
    return route


class handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass

    def _send_json(self, payload: Any, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_sse_headers(self) -> None:
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache, no-store")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()

    def _write_sse_event(self, event_name: str, payload: Any) -> None:
        data_str = json.dumps(payload, ensure_ascii=False)
        frame = f"event: {event_name}\ndata: {data_str}\n\n".encode("utf-8")
        self.wfile.write(frame)
        self.wfile.flush()

    def _read_json(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw) if raw.strip() else {}

    def do_OPTIONS(self) -> None:
        self.send_response(HTTPStatus.NO_CONTENT)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def do_GET(self) -> None:
        route = _extract_route(self.path)
        host_header = self.headers.get("Host", "")
        handled = api_router.handle_get(
            route,
            host_header=host_header,
            base_dir=ROOT_DIR,
            shared_db=None,
            default_cfg=None,
        )
        if handled is None:
            self._send_json({"error": f"Not found: {route}"}, status=HTTPStatus.NOT_FOUND)
            return
        status, payload = handled
        self._send_json(payload, status=status)

    def do_POST(self) -> None:
        route = _extract_route(self.path)
        try:
            body = self._read_json()
        except Exception as exc:
            self._send_json({"error": f"Invalid JSON: {exc}"}, status=HTTPStatus.BAD_REQUEST)
            return

        kind, status, result = api_router.handle_post(
            route,
            body=body,
            headers=self.headers,
            shared_db=None,
            lock=None,
            default_cfg=None,
            simulate_pacing=False,
        )
        if kind == "json":
            self._send_json(result, status=status)
            return

        self._send_sse_headers()
        try:
            for ev_name, ev_data in result:
                self._write_sse_event(ev_name, ev_data)
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as exc:
            try:
                self._write_sse_event("error", {"error": str(exc)})
            except Exception:
                pass
