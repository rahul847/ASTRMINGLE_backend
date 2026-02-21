from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from typing import Optional
from app.core.dependencies import get_current_user
from app.services.user_service import create_onboarding, update_user_profile
from app.core.firebase import db
import cloudinary.uploader

router = APIRouter(prefix="/profile", tags=["Profile"])

# 🔹 GET PROFILE
@router.get("/me")
def get_profile(current_user=Depends(get_current_user)):
    user_id = current_user["sub"]

    user_doc = db.collection("users").document(user_id).get()
    if not user_doc.exists:
        raise HTTPException(status_code=404, detail="User not found")

    user_data = user_doc.to_dict()

    onboarding_doc = db.collection("onboarding").document(user_id).get()
    if onboarding_doc.exists:
        user_data.update(onboarding_doc.to_dict())

    return user_data

# 🔹 ONBOARDING
@router.post("/onboarding")
def onboarding(
    name: str = Form(...),
    gender: str = Form(...),
    age: int = Form(...),
    date_of_birth: str = Form(...),
    rashi: str = Form(...),
    looking_for: str = Form(...),
    place_of_birth: Optional[str] = Form(None),
    birth_time: Optional[str] = Form(None),
    nakshatra: Optional[str] = Form(None),
    image: UploadFile | None = File(None),
    current_user=Depends(get_current_user),
):
    user_id = current_user["sub"]
    data = {
        "name": name,
        "gender": gender,
        "age": age,
        "date_of_birth": date_of_birth,
        "rashi": rashi,
        "looking_for": looking_for,
        "place_of_birth": place_of_birth,
        "birth_time": birth_time,
        "nakshatra": nakshatra,
    }

    if image:
        upload_result = cloudinary.uploader.upload(image.file)
        data["profile_image"] = upload_result["secure_url"]

    # 1️⃣ Save onboarding in its OWN collection
    create_onboarding(user_id, data)

    # 2️⃣ Only mark flag in users collection
    update_user_profile(user_id, {"onboarding_completed": True})

    return {"message": "Onboarding completed successfully"}


# 🔹 EDIT PROFILE
@router.put("/edit")
def edit_profile(
    name: str = Form(...),
    gender: str = Form(...),
    age: int = Form(...),
    date_of_birth: str = Form(...),
    rashi: str = Form(...),
    looking_for: str = Form(...),
    place_of_birth: Optional[str] = Form(None),
    birth_time: Optional[str] = Form(None),
    nakshatra: Optional[str] = Form(None),
    image: UploadFile | None = File(None),
    current_user=Depends(get_current_user),
):
    user_id = current_user["sub"]
    data = {
        "name": name,
        "gender": gender,
        "age": age,
        "date_of_birth": date_of_birth,
        "rashi": rashi,
        "looking_for": looking_for,
        "place_of_birth": place_of_birth,
        "birth_time": birth_time,
        "nakshatra": nakshatra,
    }

    # ✅ OPTIONAL IMAGE
    if image:
        upload_result = cloudinary.uploader.upload(image.file)
        data["profile_image"] = upload_result["secure_url"]

    create_onboarding(user_id, data)
    return {"message": "Profile updated successfully"}
