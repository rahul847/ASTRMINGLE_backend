from app.core.firebase import db
from datetime import datetime
import uuid

CALLS_COLLECTION = "video_calls"


def create_call(caller_id: str, receiver_id: str):
    call_id = str(uuid.uuid4())

    data = {
        "call_id": call_id,
        "caller_id": caller_id,
        "receiver_id": receiver_id,
        "status": "ringing",
        "created_at": datetime.utcnow(),
    }

    db.collection(CALLS_COLLECTION).document(call_id).set(data)

    return call_id
