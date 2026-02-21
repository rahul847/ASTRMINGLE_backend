from app.core.firebase import db
from datetime import datetime, timedelta

COLLECTION = "subscriptions"


def create_or_update_subscription(user_id, platform, transaction_id, purchase_token):
    start = datetime.utcnow()
    end = start + timedelta(days=30)

    data = {
        "user_id": user_id,
        "platform": platform,
        "plan": "30_days",
        "status": "active",
        "transaction_id": transaction_id,
        "purchase_token": purchase_token,
        "start_date": start,
        "end_date": end,
        "ai_free_used": 0,
        "ai_free_limit": 5
    }

    db.collection(COLLECTION).document(user_id).set(data, merge=True)


def get_subscription(user_id):
    doc = db.collection(COLLECTION).document(user_id).get()
    return doc.to_dict() if doc.exists else None
