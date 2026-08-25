from fastapi import FastAPI
import requests, os

app = FastAPI()

IMAGE_URL = "https://i.pinimg.com/originals/ef/89/eb/ef89ebd99876f3768ba4e9f69c660191.png" # <-- CHANGE THIS TO YOUR IMAGE

@app.get("/api/post")
def post_message():
    BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
    CHANNEL_ID = os.getenv("DISCORD_CHANNEL_ID") # right click channel > Copy ID (needs dev mode)

    url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
    
    payload = {
        "content": "Click the button under the image!",
        "embeds": [{
            "image": {"url": IMAGE_URL},
            "color": 5814783
        }],
        "components": [{
            "type": 1,
            "components": [{
                "type": 2,
                "style": 1,
                "label": "👋 Say Hi",
                "custom_id": "hi_button"
            }]
        }]
    }

    r = requests.post(url, json=payload, headers={
        "Authorization": f"Bot {BOT_TOKEN}",
        "Content-Type": "application/json"
    })
    
    return {"status": r.status_code, "response": r.text}