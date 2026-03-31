from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import requests
import os
import json

BOT_TOKEN  = os.environ.get("BOT_TOKEN")
CHAT_ID    = os.environ.get("CHAT_ID")
SECRET_KEY = os.environ.get("SECRET_KEY")

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"nXuu Alert Server is running on Vercel!")

    def do_POST(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        key = params.get("key", [None])[0]

        if SECRET_KEY and key != SECRET_KEY:
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b"Unauthorized")
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")

        try:
            data = json.loads(body)
            message = data.get("text", "")
        except:
            message = body

        if not message:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"No message")
            return

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {"chat_id": CHAT_ID, "text": message}
        requests.post(url, json=payload)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")
