from fastapi import APIRouter, HTTPException
from app.schemas.auth import SignupRequest, LoginRequest, AuthResponse
from app.services.auth_service import signup_user, login_user

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup", response_model=AuthResponse)
def signup(payload: SignupRequest):
    try:
        token = signup_user(
            payload.fullname,
            payload.email,
            payload.password
        )
        return {"access_token": token}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest):
    try:
        token = login_user(payload.email, payload.password)
        return {"access_token": token}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
