from flask import Flask
import os, requests

app = Flask(__name__)

@app.route("/api/post", methods=["GET"])
def post():
    BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
    CHANNEL_ID = os.getenv("DISCORD_CHANNEL_ID")
    
    url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
    headers = {"Authorization": f"Bot {BOT_TOKEN}"}
    data = {"content": "https://i.pinimg.com/originals/ef/89/eb/ef89ebd99876f3768ba4e9f69c660191.png", "embeds": [{"image": {"url": "https://i.pinimg.com/originals/ef/89/eb/ef89ebd99876f3768ba4e9f69c660191.png"}}]}
    
    r = requests.post(url, json=data, headers=headers)
    return f"Posted: {r.status_code} {r.text}"

app = app