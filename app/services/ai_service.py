from datetime import date, datetime
import json

from app.core.firebase import db
from app.core.gemini import generate_content
from app.prompts.detailed_horoscope_prompt import detailed_horoscope_prompt
from app.prompts.chat_prompt import chat_prompt
from app.prompts.dashboard_prompt import dashboard_prompt
from app.services.subscription_service import get_subscription


def get_dashboard_ai_data(user: dict) -> dict:
    """
    Handles:
    - cache lookup
    - prompt generation
    - Gemini call
    - Firestore persistence
    """

    rashi = user["rashi"]
    today = str(date.today())
    doc_id = f"{rashi}_{today}"

    ref = db.collection("daily_dashboard").document(doc_id)
    cached = ref.get()

    if cached.exists:
        return cached.to_dict()

    prompt = dashboard_prompt(rashi)
    response = generate_content(prompt)

    data = json.loads(response.text)
    data["rashi"] = rashi
    data["date"] = today

    ref.set(data)
    return data


def get_daily_horoscope_detail(user: dict) -> dict:
    """
    Handles:
    - cache lookup
    - Gemini generation
    - Firestore persistence
    """

    rashi = user["rashi"]
    today = str(date.today())
    doc_id = f"{rashi}_{today}"

    ref = db.collection("daily_horoscope_detail").document(doc_id)
    cached = ref.get()

    if cached.exists:
        return cached.to_dict()

    prompt = detailed_horoscope_prompt(rashi)
    response = generate_content(prompt)

    data = json.loads(response.text)
    data["rashi"] = rashi
    data["date"] = today

    ref.set(data)
    return data


def ask_ai_question(user_id: str, category: str, question: str) -> dict:
    """
    Handles:
    - loading conversation history
    - prompt building
    - Gemini call
    - persistence
    """

    conv_ref = (
        db.collection("ai_conversations")
        .where("user_id", "==", user_id)
        .order_by("created_at", direction="DESCENDING")
        .limit(5)
        .stream()
    )

    history = [c.to_dict() for c in conv_ref]

    prompt = chat_prompt(category, question, history)
    response = generate_content(prompt)

    answer = response.text

    db.collection("ai_conversations").add({
        "user_id": user_id,
        "category": category,
        "question": question,
        "answer": answer,
        "created_at": datetime.utcnow(),
    })
        # 🔹 Update free AI usage count
    sub = get_subscription(user_id)

    if sub:
        # If not active paid plan → increase free usage
        if sub.get("status") != "active":
            db.collection("subscriptions").document(user_id).update({
                "ai_free_used": sub.get("ai_free_used", 0) + 1
            })
    else:
        # First time user → create free record
        db.collection("subscriptions").document(user_id).set({
            "user_id": user_id,
            "status": "free",
            "ai_free_used": 1,
            "ai_free_limit": 5,
            "created_at": datetime.utcnow()
        })


    return {
        "question": question,
        "answer": answer,
        "category": category,
    }


def get_ai_history(user_id: str, limit: int = 10) -> list[dict]:
    """
    Returns recent AI conversations for a user
    """

    convs = (
        db.collection("ai_conversations")
        .where("user_id", "==", user_id)
        .order_by("created_at", direction="DESCENDING")
        .limit(limit)
        .stream()
    )

    return [c.to_dict() for c in convs]
