"""Web server for PharmaBot.

Uses Flask when it is installed and falls back to the standard library's
http.server otherwise, so the app starts on a machine with nothing installed.
The HTTP API is identical either way, which means the front end does not care
which path it took.
"""
import json
import mimetypes
import threading
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import config
from .engine import PharmaBot

WEB = config.ROOT / "web"
_bot = None
_lock = threading.Lock()


def bot():
    global _bot
    with _lock:
        if _bot is None:
            _bot = PharmaBot(verbose=True)
    return _bot


# --------------------------------------------------------------------------
# API handlers, shared by both servers. Each returns (status, payload).
# --------------------------------------------------------------------------
def api_ask(body):
    q = (body or {}).get("question", "")
    k = int((body or {}).get("k") or config.TOP_K)
    ms = (body or {}).get("min_score")
    use_llm = (body or {}).get("use_llm")
    try:
        res = bot().ask(q, k=k, min_score=float(ms) if ms is not None else None,
                        use_llm=use_llm)
        return 200, res
    except Exception as e:  # never 500 at the user
        return 200, {"status": "error", "answer": f"Something went wrong: {e}", "sources": [],
                     "detected": {}, "trace": {}, "disclaimer": config.DISCLAIMER,
                     "latency_ms": 0, "notes": [], "cited": []}


def api_stats(_=None):
    s = bot().stats()
    s["version"] = __import__("pharmabot").__version__
    report = config.DATA_DIR / "dataset_report.txt"
    s["dataset_report"] = report.read_text(encoding="utf-8") if report.exists() else ""
    ev = config.ROOT / "eval" / "results" / "summary.json"
    s["evaluation"] = json.loads(ev.read_text(encoding="utf-8")) if ev.exists() else None
    return 200, s


def api_drugs(_=None):
    return 200, {"drugs": bot().drug_list()}


def api_conditions(_=None):
    return 200, {"conditions": sorted(bot().conditions(), key=lambda c: -c["count"])}


def api_drug(slug):
    b = bot()
    d = b.drugs.get(slug)
    if not d:
        return 404, {"error": "not found"}
    return 200, {"drug": d}


def api_interactions(body):
    """Interaction checker tab: n medicines in, pairwise findings out."""
    return 200, bot().check_interactions((body or {}).get("drugs") or [])


ROUTES_POST = {"/api/ask": api_ask, "/api/interactions": api_interactions}
ROUTES_GET = {"/api/stats": api_stats, "/api/drugs": api_drugs,
              "/api/conditions": api_conditions}


def static_file(path):
    name = "index.html" if path in ("/", "") else path.lstrip("/")
    if name == "chat":
        name = "chat.html"
    f = (WEB / name).resolve()
    try:
        f.relative_to(WEB.resolve())
    except ValueError:
        return None, None
    if not f.is_file():
        return None, None
    ctype = mimetypes.guess_type(str(f))[0] or "application/octet-stream"
    return f.read_bytes(), ctype


# --------------------------------------------------------------------------
def run_flask():
    from flask import Flask, Response, request

    app = Flask(__name__, static_folder=None)

    @app.route("/", defaults={"path": ""})
    @app.route("/<path:path>")
    def catch_all(path):
        data, ctype = static_file("/" + path)
        if data is None:
            return Response("Not found", status=404)
        return Response(data, mimetype=ctype)

    @app.route("/api/<name>", methods=["GET", "POST"])
    def api(name):
        route = "/api/" + name
        if request.method == "POST" and route in ROUTES_POST:
            status, payload = ROUTES_POST[route](request.get_json(silent=True) or {})
        elif route in ROUTES_GET:
            status, payload = ROUTES_GET[route]()
        elif route.startswith("/api/drug/"):
            status, payload = api_drug(name.split("/", 1)[1])
        else:
            status, payload = 404, {"error": "unknown endpoint"}
        return Response(json.dumps(payload, ensure_ascii=False), status=status,
                        mimetype="application/json")

    @app.route("/api/drug/<slug>")
    def drug(slug):
        status, payload = api_drug(slug)
        return Response(json.dumps(payload, ensure_ascii=False), status=status,
                        mimetype="application/json")

    app.run(host=config.HOST, port=config.PORT, debug=False, threaded=True)


def run_stdlib():
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def _send(self, status, body, ctype):
            if isinstance(body, str):
                body = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, status, payload):
            self._send(status, json.dumps(payload, ensure_ascii=False), "application/json")

        def do_GET(self):
            path = urlparse(self.path).path
            if path in ROUTES_GET:
                return self._json(*ROUTES_GET[path]())
            if path.startswith("/api/drug/"):
                return self._json(*api_drug(path.rsplit("/", 1)[-1]))
            data, ctype = static_file(path)
            if data is None:
                return self._send(404, "Not found", "text/plain")
            return self._send(200, data, ctype)

        def do_POST(self):
            path = urlparse(self.path).path
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            try:
                body = json.loads(raw.decode("utf-8") or "{}")
            except Exception:
                body = {}
            if path in ROUTES_POST:
                return self._json(*ROUTES_POST[path](body))
            return self._json(404, {"error": "unknown endpoint"})

    srv = ThreadingHTTPServer((config.HOST, config.PORT), Handler)
    srv.serve_forever()


def serve():
    bot()   # load before announcing, so the first question is fast
    url = f"http://{config.HOST}:{config.PORT}/"
    print(f"\n  PharmaBot is running at  {url}\n  Press Ctrl+C to stop.\n")
    try:
        import flask  # noqa: F401
        run_flask()
    except ImportError:
        run_stdlib()


if __name__ == "__main__":
    serve()
