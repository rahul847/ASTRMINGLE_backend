from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    FIREBASE_PROJECT_ID: str
    FIREBASE_PRIVATE_KEY_PATH: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    JWT_EXPIRE_MINUTES: int
    CLOUDINARY_CLOUD_NAME:str
    CLOUDINARY_API_KEY:str
    CLOUDINARY_API_SECRET:str
    GEMINI_API_KEY:str

    class Config:
        env_file = ".env"

settings = Settings()
