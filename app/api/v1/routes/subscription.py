from fastapi import APIRouter, Depends
from datetime import datetime
from app.services.subscription_service import create_or_update_subscription, get_subscription
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/subscription", tags=["Subscription"])


@router.get("/alert")
def plan_alert(current_user=Depends(get_current_user)):
    sub = get_subscription(current_user["sub"])

    if not sub:
        return {"alert": False}

    days_left = (sub["end_date"] - datetime.utcnow()).days

    return {
        "alert": days_left <= 5,
        "days_left": days_left
    }

@router.post("/verify")
def verify_payment(
    platform: str,
    transaction_id: str,
    purchase_token: str,
    current_user=Depends(get_current_user)
):
    create_or_update_subscription(
        current_user["sub"],
        platform,
        transaction_id,
        purchase_token
    )

    return {"message": "Subscription activated"}
