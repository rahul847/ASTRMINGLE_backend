from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user
from app.core.subscription_guard import subscription_guard
from app.services.chat_service import (
    create_or_get_room,
    list_rooms,
    get_messages
)

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/create/{other_user_id}")
def create_room(other_user_id: str, current_user=Depends(get_current_user),sub=Depends(subscription_guard("chat"))):
    user_id = current_user["sub"]
    room_id = create_or_get_room(user_id, other_user_id)
    return {"room_id": room_id}


@router.get("/rooms")
def my_rooms(current_user=Depends(get_current_user),sub=Depends(subscription_guard("chat"))):
    return list_rooms(current_user["sub"])


@router.get("/messages/{room_id}")
def room_messages(room_id: str, current_user=Depends(get_current_user),sub=Depends(subscription_guard("chat"))):
    return get_messages(room_id)
