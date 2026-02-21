from app.core.firebase import db
from datetime import datetime

USERS_COLLECTION = "users"

def update_user_profile(user_id: str, data: dict):
    data["updated_at"] = datetime.utcnow()
    db.collection(USERS_COLLECTION).document(user_id).update(data)


ONBOARDING_COLLECTION = "onboarding"

def create_onboarding(user_id: str, data: dict):
    data["user_id"] = user_id
    data["created_at"] = datetime.utcnow()
    data["updated_at"] = datetime.utcnow()

    db.collection(ONBOARDING_COLLECTION).document(user_id).set(data, merge=True)

