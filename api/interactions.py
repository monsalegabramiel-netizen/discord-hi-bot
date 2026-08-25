from fastapi import FastAPI, Request, Response
from nacl.signing import VerifyKey
from nacl.exceptions import BadSignatureError
import os
import json

app = FastAPI()
PUBLIC_KEY = os.getenv("DISCORD_PUBLIC_KEY")

@app.post("/api/interactions")
async def handle_interaction(request: Request):
    signature = request.headers.get("X-Signature-Ed25519")
    timestamp = request.headers.get("X-Signature-Timestamp")
    body = await request.body()

    # Verify it's from Discord
    if PUBLIC_KEY:
        try:
            vk = VerifyKey(bytes.fromhex(PUBLIC_KEY))
            vk.verify(f"{timestamp}".encode() + body, bytes.fromhex(signature))
        except BadSignatureError:
            return Response(status_code=401, content="bad sig")

    data = json.loads(body)

    # 1 = Discord PING
    if data["type"] == 1:
        return {"type": 1}

    # 3 = Button clicked
    if data["type"] == 3:
        user = data.get("member", {}).get("user") or data.get("user")
        user_id = user["id"]
        # type 4 = reply in channel
        return {
            "type": 4,
            "data": {
                "content": f"hi hello <@{user_id}>! 👋 thanks for clicking",
                "allowed_mentions": {"parse": ["users"]}
            }
        }

    return {"type": 4, "data": {"content": "hello"}}

# Vercel needs this
from fastapi.middleware.trustedhost import TrustedHostMiddleware