"""Local HTTP server for the 青禾轻食 FreshBowl Mac-style Agent Workbench."""

from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import threading
from typing import Any, Dict

import api_router
from store_data import StoreDatabase


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "public")

DB = StoreDatabase()
DB_LOCK = threading.Lock()
LLM_CONFIG: Dict[str, Any] = {
    "mode": "deepseek" if os.environ.get("DEEPSEEK_API_KEY", "").strip() else "local",
    "api_key": "",
}


class WorkbenchHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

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

    def do_GET(self) -> None:
        path = self.path.split("?")[0]
        with DB_LOCK:
            handled = api_router.handle_get(
                path,
                host_header=self.headers.get("Host", ""),
                base_dir=BASE_DIR,
                shared_db=DB,
                default_cfg=LLM_CONFIG,
            )
        if handled is not None:
            status, payload = handled
            self._send_json(payload, status=status)
            return

        if path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:
        path = self.path.split("?")[0]
        try:
            body = self._read_json()
        except Exception as exc:
            self._send_json({"error": f"Invalid JSON: {exc}"}, status=HTTPStatus.BAD_REQUEST)
            return

        with DB_LOCK:
            kind, status, result = api_router.handle_post(
                path,
                body=body,
                headers=self.headers,
                shared_db=DB,
                lock=DB_LOCK,
                default_cfg=LLM_CONFIG,
                simulate_pacing=True,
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


def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:
    httpd = ThreadingHTTPServer((host, port), WorkbenchHandler)
    print(f"FreshBowl AI Workbench running at http://{host}:{port}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8765"))
    run_server(port=port)
