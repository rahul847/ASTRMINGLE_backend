from fastapi import Depends, HTTPException
from datetime import datetime
from app.core.dependencies import get_current_user
from app.services.subscription_service import get_subscription

FREE_AI_LIMIT = 5


def subscription_guard(feature: str):
    """
    feature values:
    - "ai"
    - "chat"
    - "video"
    """

    def guard(current_user=Depends(get_current_user)):
        user_id = current_user["sub"]
        sub = get_subscription(user_id)

        # 🔹 No subscription record → treat as free user
        if not sub:
            if feature == "ai":
                return {"user_id": user_id, "free": True}

            # Chat / Video must be paid
            raise HTTPException(402, "Subscription required")

        # 🔹 Paid & active subscription
        if sub.get("status") == "active" and sub.get("end_date") > datetime.utcnow():
            return {"user_id": user_id, "free": False}

        # 🔹 If AI feature → allow free limit
        if feature == "ai":
            used = sub.get("ai_free_used", 0)

            if used >= FREE_AI_LIMIT:
                raise HTTPException(402, "Free AI limit over. Please subscribe.")

            return {"user_id": user_id, "free": True}

        # 🔹 Chat / Video always require active plan
        raise HTTPException(402, "Subscription expired or required")

    return guard
