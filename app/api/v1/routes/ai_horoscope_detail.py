from fastapi import APIRouter, Depends

from app.core.profile_guard import profile_completed_guard
from app.core.firebase import db
from app.services.ai_service import get_daily_horoscope_detail

router = APIRouter(prefix="/ai", tags=["AI"])


@router.get("/daily-horoscope-detail")
def daily_horoscope_detail(current_user=Depends(profile_completed_guard)):
    user_id = current_user["sub"]
    user = db.collection("onboarding").document(user_id).get().to_dict()

    return get_daily_horoscope_detail(user)
