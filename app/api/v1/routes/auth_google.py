from fastapi import APIRouter, HTTPException
from firebase_admin import auth
from app.core.firebase import db
from app.core.security import create_access_token
from datetime import datetime

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/google")
def google_login(id_token: str):
    try:
        decoded = auth.verify_id_token(id_token)

        uid = decoded["uid"]
        email = decoded.get("email")
        name = decoded.get("name")

        user_ref = db.collection("users").document(uid)
        user_doc = user_ref.get()

        if not user_doc.exists:
            user_ref.set({
                "user_id": uid,
                "email": email,
                "name": name,
                "onboarding_completed": False,
                "created_at": datetime.utcnow()
            })

        jwt_token = create_access_token({"sub": uid, "email": email})

        return {
            "access_token": jwt_token,
            "token_type": "bearer",
            "user_id": uid
        }

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid Google token")
