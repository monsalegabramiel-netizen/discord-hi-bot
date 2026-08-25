from http.server import BaseHTTPRequestHandler
import json, os
from nacl.signing import VerifyKey

PUBLIC_KEY = os.getenv("DISCORD_PUBLIC_KEY")

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8')
        signature = self.headers.get("X-Signature-Ed25519")
        timestamp = self.headers.get("X-Signature-Timestamp")

        try:
            verify_key = VerifyKey(bytes.fromhex(PUBLIC_KEY))
            verify_key.verify(f"{timestamp}{body}".encode(), bytes.fromhex(signature))
        except Exception:
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b"invalid signature")
            return

        data = json.loads(body)
        
        # PING
        if data["type"] == 1:
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"type": 1}).encode())
            return

        # /hi command
        if data["type"] == 2:
            response = {
                "type": 4,
                "data": {
                    "content": "hi",
                    "embeds": [{"image": {"url": "https://i.imgur.com/8Km9tLL.png"}}]
                }
            }
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            return