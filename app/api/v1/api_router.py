from fastapi import APIRouter
from app.api.v1.routes import ai_chat, ai_dashboard, ai_horoscope_detail, auth, auth_apple, auth_google, profile,matching,chat, subscription, video_call

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(profile.router)
api_router.include_router(ai_dashboard.router)
api_router.include_router(ai_chat.router)
api_router.include_router(ai_horoscope_detail.router)
api_router.include_router(matching.router)
api_router.include_router(chat.router)
api_router.include_router(auth_google.router)
api_router.include_router(auth_apple.router)
api_router.include_router(video_call.router)
api_router.include_router(subscription.router)
