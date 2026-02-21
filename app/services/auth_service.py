from app.core.firebase import db
from app.core.security import hash_password, verify_password, create_access_token
from datetime import datetime
import uuid

USERS_COLLECTION = "users"
MAX_PASSWORD_LENGTH = 64
MIN_PASSWORD_LENGTH = 8

def signup_user(fullname: str, email: str, password: str):
    users_ref = db.collection(USERS_COLLECTION)
    existing = users_ref.where("email", "==", email).limit(1).get()

    if existing:
        raise ValueError("Email already registered")

    user_id = str(uuid.uuid4())
    if len(password) < MIN_PASSWORD_LENGTH or len(password) > MAX_PASSWORD_LENGTH:
        raise ValueError("Password must be between 8 and 64 characters")

    password_hash = hash_password(password)

    users_ref.document(user_id).set({
        "id": user_id,
        "fullname": fullname,
        "email": email,
        "password_hash": password_hash,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    })

    token = create_access_token({"sub": user_id, "email": email})
    return token


def login_user(email: str, password: str):
    users_ref = db.collection(USERS_COLLECTION)
    docs = users_ref.where("email", "==", email).limit(1).get()

    if not docs:
        raise ValueError("Invalid credentials")

    user = docs[0].to_dict()

    if not verify_password(password, user["password_hash"]):
        raise ValueError("Invalid credentials")

    token = create_access_token({"sub": user["id"], "email": email})
    return token
