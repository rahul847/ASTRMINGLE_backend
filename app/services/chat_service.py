from app.core.firebase import db
from datetime import datetime

ROOM_COLLECTION = "chat_rooms"
MSG_COLLECTION = "messages"


def make_room_id(user1: str, user2: str):
    return "_".join(sorted([user1, user2]))


def create_or_get_room(user1: str, user2: str):
    room_id = make_room_id(user1, user2)

    ref = db.collection(ROOM_COLLECTION).document(room_id)
    doc = ref.get()

    if not doc.exists:
        ref.set({
            "room_id": room_id,
            "participants": [user1, user2],
            "created_at": datetime.utcnow(),
            "last_message": None,
            "last_message_time": None,
        })

    return room_id


def save_message(room_id, sender, receiver, text):
    data = {
        "room_id": room_id,
        "sender_id": sender,
        "receiver_id": receiver,
        "text": text,
        "created_at": datetime.utcnow(),
    }

    db.collection(MSG_COLLECTION).add(data)

    # update room last message
    db.collection(ROOM_COLLECTION).document(room_id).update({
        "last_message": text,
        "last_message_time": datetime.utcnow()
    })

def list_rooms(user_id):
    rooms = db.collection(ROOM_COLLECTION) \
        .where("participants", "array_contains", user_id) \
        .stream()

    return [r.to_dict() for r in rooms]


def get_messages(room_id, limit=50):
    msgs = db.collection(MSG_COLLECTION) \
        .where("room_id", "==", room_id) \
        .order_by("created_at") \
        .limit(limit) \
        .stream()

    return [m.to_dict() for m in msgs]

