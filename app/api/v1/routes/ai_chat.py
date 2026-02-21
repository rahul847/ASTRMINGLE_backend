from fastapi import APIRouter, Depends

from app.core.profile_guard import profile_completed_guard
from app.core.subscription_guard import subscription_guard
from app.services.ai_service import (
    ask_ai_question,
    get_ai_history,
)
from app.schemas.ai import AIAskRequest

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/ask")
def ai_ask(
    payload: AIAskRequest,
    current_user=Depends(profile_completed_guard),
     sub=Depends(subscription_guard("ai"))
):
    user_id = current_user["sub"]

    return ask_ai_question(
        user_id=user_id,
        category=payload.category,
        question=payload.question,
    )


@router.get("/history")
def ai_history(current_user=Depends(profile_completed_guard)):
    user_id = current_user["sub"]

    return get_ai_history(user_id)
