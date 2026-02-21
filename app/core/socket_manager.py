from fastapi import WebSocket

active_rooms = {}


async def connect(room_id, ws: WebSocket):
    await ws.accept()
    active_rooms.setdefault(room_id, []).append(ws)


def disconnect(room_id, ws: WebSocket):
    active_rooms[room_id].remove(ws)


async def broadcast(room_id, message):
    for ws in active_rooms.get(room_id, []):
        await ws.send_json(message)
