from fastapi import APIRouter, Depends
from app.core.subscription_guard import subscription_guard
from app.core.dependencies import get_current_user
from app.services.call_service import create_call
from fastapi import WebSocket

router = APIRouter(prefix="/call", tags=["Video Call"])
active_calls = {}

@router.post("/start/{receiver_id}")
def start_call(receiver_id: str, current_user=Depends(get_current_user),sub=Depends(subscription_guard("video"))):
    caller_id = current_user["sub"]

    call_id = create_call(caller_id, receiver_id)

    return {
        "call_id": call_id,
        "status": "ringing"
    }

@router.websocket("/ws/video/{call_id}/{user_id}")
async def video_ws(websocket: WebSocket, call_id: str, user_id: str):
    await websocket.accept()

    if call_id not in active_calls:
        active_calls[call_id] = []

    active_calls[call_id].append(websocket)

    try:
        while True:
            data = await websocket.receive_json()

            # Forward to other user
            for conn in active_calls[call_id]:
                if conn != websocket:
                    await conn.send_json(data)

    except:
        active_calls[call_id].remove(websocket)

# const socket = new WebSocket(
#   `ws://yourserver/call/ws/video/${call_id}/${user_id}`
# );