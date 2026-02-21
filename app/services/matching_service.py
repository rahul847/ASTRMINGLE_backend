from app.core.firebase import db
from datetime import datetime

ONBOARDING_COLLECTION = "onboarding"


def get_user_onboarding(user_id: str):
    doc = db.collection(ONBOARDING_COLLECTION).document(user_id).get()
    if doc.exists:
        return doc.to_dict()
    return None


def calculate_guna_score(user1: dict, user2: dict) -> int:
    score = 0

    # 🌙 Rashi match (12 points)
    if user1.get("rashi") == user2.get("rashi"):
        score += 12

    # ⭐ Nakshatra match (8 points)
    if user1.get("nakshatra") and user1.get("nakshatra") == user2.get("nakshatra"):
        score += 8

    # 🎂 Age compatibility (6 points)
    age_diff = abs(user1.get("age", 0) - user2.get("age", 0))
    if age_diff <= 2:
        score += 6
    elif age_diff <= 5:
        score += 3

    # 📍 Same place bonus (4 points)
    if user1.get("place_of_birth") and user1.get("place_of_birth") == user2.get("place_of_birth"):
        score += 4

    # 🕒 Birth time present both (6 points)
    if user1.get("birth_time") and user2.get("birth_time"):
        score += 6

    return min(score, 36)


def get_matches(user_id: str, page: int = 1, limit: int = 15):
    current_user = get_user_onboarding(user_id)

    if not current_user:
        print(f"[MATCHING] No onboarding doc found for user_id={user_id}")
        return []

    # Filter by opposite gender
    current_gender = (current_user.get("gender") or "").lower().strip()
    print(f"[MATCHING] current_gender='{current_gender}'")

    if current_gender == "male":
        opposite_gender = "female"
    elif current_gender == "female":
        opposite_gender = "male"
    else:
        opposite_gender = None

    print(f"[MATCHING] filtering for opposite_gender='{opposite_gender}'")

    if opposite_gender:
        all_users = db.collection(ONBOARDING_COLLECTION) \
            .where("gender", "==", opposite_gender) \
            .stream()
    else:
        # Unknown gender — show all except self
        all_users = db.collection(ONBOARDING_COLLECTION).stream()

    matches = []

    for doc in all_users:
        data = doc.to_dict()

        # skip self
        if data.get("user_id") == user_id:
            continue

        score = calculate_guna_score(current_user, data)
        match_percentage = round(score * 100 / 36)

        matches.append({
            "user_id": data["user_id"],
            "name": data.get("name"),
            "age": data.get("age"),
            "gender": data.get("gender"),
            "date_of_birth": data.get("date_of_birth"),
            "rashi": data.get("rashi"),
            "nakshatra": data.get("nakshatra"),
            "place_of_birth": data.get("place_of_birth"),
            "birth_time": data.get("birth_time"),
            "looking_for": data.get("looking_for"),
            "occupation": data.get("occupation"),
            "height": data.get("height"),
            "about": data.get("about"),
            "diet": data.get("diet"),
            "languages": data.get("languages"),
            "gotra": data.get("gotra"),
            "manglik": data.get("manglik"),
            "profile_image": data.get("profile_image"),
            "guna_score": score,
            "match_percentage": match_percentage,
        })

    # 🔥 Sort by highest guna score
    matches = sorted(matches, key=lambda x: x["guna_score"], reverse=True)

    # 📄 Pagination
    start = (page - 1) * limit
    end = start + limit

    return matches[start:end]

def get_match_detail(current_user_id: str, match_user_id: str):
    current_user = get_user_onboarding(current_user_id)
    match_user = get_user_onboarding(match_user_id)

    if not match_user:
        return None

    score = calculate_guna_score(current_user, match_user)
    match_percentage = round(score * 100 / 36)

    return {
        "user_id": match_user["user_id"],
        "name": match_user.get("name"),
        "gender": match_user.get("gender"),
        "age": match_user.get("age"),
        "date_of_birth": match_user.get("date_of_birth"),
        "place_of_birth": match_user.get("place_of_birth"),
        "birth_time": match_user.get("birth_time"),
        "rashi": match_user.get("rashi"),
        "nakshatra": match_user.get("nakshatra"),
        "profile_image": match_user.get("profile_image"),
        "guna_score": score,
        "guna_out_of": 36,
        "match_percentage": match_percentage,
        "looking_for": match_user.get("looking_for"),
        "gotra": match_user.get("gotra"),
        "manglik": match_user.get("manglik"),
        "height": match_user.get("height"),
        "occupation": match_user.get("occupation"),
        "about": match_user.get("about"),
        "diet": match_user.get("diet"),
        "languages": match_user.get("languages"),
    }
