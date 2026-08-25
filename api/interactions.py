from flask import Flask, request, jsonify
import os
from nacl.signing import VerifyKey
from nacl.exceptions import BadSignatureError
import requests

app = Flask(__name__)

PUBLIC_KEY = os.getenv("DISCORD_PUBLIC_KEY")

@app.route("/api/interactions", methods=["POST"])
def interactions():
    signature = request.headers.get("X-Signature-Ed25519")
    timestamp = request.headers.get("X-Signature-Timestamp")
    body = request.get_data(as_text=True)

    try:
        verify_key = VerifyKey(bytes.fromhex(PUBLIC_KEY))
        verify_key.verify(f"{timestamp}{body}".encode(), bytes.fromhex(signature))
    except Exception:
        return "invalid request signature", 401

    data = request.json
    if data["type"] == 1:  # PING
        return jsonify({"type": 1})

    if data["type"] == 2:  # SLASH COMMAND
        if data["data"]["name"] == "hi":
            return jsonify({
                "type": 4,
                "data": {
                    "content": "https://i.imgur.com/8Km9tLL.png",
                    "embeds": [{
                        "image": {"url": "https://i.imgur.com/8Km9tLL.png"}
                    }]
                }
            })

    return jsonify({"type": 4, "data": {"content": "unknown"}})

# Vercel needs this
app = app