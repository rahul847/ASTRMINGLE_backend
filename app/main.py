from fastapi import FastAPI
from app.api.v1.api_router import api_router
from fastapi import WebSocket
from app.core.socket_manager import connect, disconnect, broadcast
from app.services.chat_service import save_message

app = FastAPI(title="Astrology Backend")
from app.core import cloudinary   # Initialize Cloudinary configuration

@app.websocket("/ws/chat/{room_id}/{sender}/{receiver}")
async def chat_ws(ws: WebSocket, room_id: str, sender: str, receiver: str):
    await connect(room_id, ws)

    try:
        while True:
            data = await ws.receive_json()

            save_message(room_id, sender, receiver, data["text"])
            await broadcast(room_id, data)

    except Exception:
        disconnect(room_id, ws)

app.include_router(api_router, prefix="/api/v1")
