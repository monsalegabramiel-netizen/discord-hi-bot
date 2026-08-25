from http.server import BaseHTTPRequestHandler
import os, requests, json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
        CHANNEL_ID = os.getenv("DISCORD_CHANNEL_ID")
        
        url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
        headers = {"Authorization": f"Bot {BOT_TOKEN}"}
        data = {"content": "hi", "embeds": [{"image": {"url": "https://i.pinimg.com/originals/ef/89/eb/ef89ebd99876f3768ba4e9f69c660191.png"}}]}
        
        r = requests.post(url, json=data, headers=headers)
        
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(f"Posted: {r.status_code} {r.text}".encode())