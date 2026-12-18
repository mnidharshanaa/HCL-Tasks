"""Run AI Shark Tank locally. Needs Python 3 and Ollama. No API key."""
import json, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MODEL = "llama3.2"  # free local model run by Ollama
PAGE = Path(__file__).with_name("ai-shark-tank.html")


class App(BaseHTTPRequestHandler):
    def reply(self, code, text, kind="text/plain"):
        data = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.reply(200, PAGE.read_text(encoding="utf-8"), "text/html")

    def do_POST(self):
        prompt = self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8")
        body = {"model": MODEL, "prompt": prompt, "stream": False}
        req = urllib.request.Request(
            "http://localhost:11434/api/generate", json.dumps(body).encode(),
            {"content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                self.reply(200, json.load(r)["response"])
        except urllib.error.HTTPError as e:
            self.reply(500, e.read().decode("utf-8", "replace"))
        except Exception as e:
            self.reply(500, str(e))


print("Open http://localhost:8000 in your browser. Press Ctrl+C to stop.")
ThreadingHTTPServer(("127.0.0.1", 8000), App).serve_forever()
