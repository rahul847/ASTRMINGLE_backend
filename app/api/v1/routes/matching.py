from fastapi import APIRouter, Depends, Query
from app.core.dependencies import get_current_user
from app.services.matching_service import get_match_detail, get_matches
from app.core.firebase import db

router = APIRouter(prefix="/matching", tags=["Matching"])


@router.post("/seed-test-users")
def seed_test_users(current_user=Depends(get_current_user)):
    """Creates 3 fake female test users in Firestore for testing matches"""
    import uuid
    from datetime import datetime

    test_users = [
        {
            "user_id": f"test_female_{uuid.uuid4().hex[:8]}",
            "name": "Priya Sharma",
            "gender": "female",
            "age": 25,
            "date_of_birth": "03/15/2000",
            "rashi": "Aries (Mesh)",
            "nakshatra": "Ashwini",
            "place_of_birth": "Mumbai",
            "birth_time": "10:30",
            "looking_for": "Marriage",
            "occupation": "Software Engineer",
            "height": "5'4\"",
            "about": "Spiritual, family-oriented and love yoga.",
            "diet": "Vegetarian",
            "languages": "Hindi, English",
            "gotra": "Kashyap",
            "manglik": "No",
        },
        {
            "user_id": f"test_female_{uuid.uuid4().hex[:8]}",
            "name": "Anjali Patel",
            "gender": "female",
            "age": 27,
            "date_of_birth": "06/20/1998",
            "rashi": "Leo (Simha)",
            "nakshatra": "Magha",
            "place_of_birth": "Delhi",
            "birth_time": "14:00",
            "looking_for": "Marriage",
            "occupation": "Doctor",
            "height": "5'5\"",
            "about": "Passionate about Ayurveda and traditional values.",
            "diet": "Vegetarian",
            "languages": "Hindi, Gujarati",
            "gotra": "Bharadwaj",
            "manglik": "Yes",
        },
        {
            "user_id": f"test_female_{uuid.uuid4().hex[:8]}",
            "name": "Kavya Nair",
            "gender": "female",
            "age": 24,
            "date_of_birth": "09/10/2001",
            "rashi": "Aries (Mesh)",
            "nakshatra": "Ashwini",
            "place_of_birth": "Bangalore",
            "birth_time": "08:15",
            "looking_for": "Friendship",
            "occupation": "Designer",
            "height": "5'3\"",
            "about": "Creative soul who loves astrology and art.",
            "diet": "Non-Vegetarian",
            "languages": "Malayalam, English",
            "gotra": "Vishwamitra",
            "manglik": "No",
        },
    ]

    created = []
    for user in test_users:
        user["created_at"] = datetime.utcnow()
        user["updated_at"] = datetime.utcnow()
        db.collection("onboarding").document(user["user_id"]).set(user)
        created.append({"user_id": user["user_id"], "name": user["name"]})

    return {"message": f"Created {len(created)} test users", "users": created}


@router.get("/debug")
def debug_matching(current_user=Depends(get_current_user)):
    """Debug endpoint - shows what's in the onboarding collection"""
    user_id = current_user["sub"]
    all_docs = db.collection("onboarding").stream()
    users = []
    for doc in all_docs:
        d = doc.to_dict()
        users.append({
            "user_id": d.get("user_id"),
            "name": d.get("name"),
            "gender": d.get("gender"),
            "rashi": d.get("rashi"),
            "is_me": d.get("user_id") == user_id,
        })
    return {"total_users": len(users), "your_id": user_id, "users": users}


@router.get("/")
def match_users(
    page: int = Query(1, ge=1),
    limit: int = Query(10, le=50),
    current_user=Depends(get_current_user),
):
    user_id = current_user["sub"]
    print(f"[MATCHING] user_id={user_id}")

    result = get_matches(user_id, page, limit)
    print(f"[MATCHING] found {len(result)} matches")

    return result


@router.get("/{match_user_id}")
def match_detail(
    match_user_id: str,
    current_user=Depends(get_current_user),
):
    user_id = current_user["sub"]

    result = get_match_detail(user_id, match_user_id)

    if not result:
        return {"message": "Match not found"}

    return result