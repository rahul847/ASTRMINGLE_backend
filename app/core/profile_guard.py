from fastapi import Depends, HTTPException
from app.core.dependencies import get_current_user
from app.core.firebase import db

def profile_completed_guard(
    current_user=Depends(get_current_user)
):
    user_id = current_user["sub"]
    user = db.collection("users").document(user_id).get().to_dict()

    if not user or not user.get("onboarding_completed"):
        raise HTTPException(
            status_code=403,
            detail="Profile onboarding not completed"
        )

    return current_user
