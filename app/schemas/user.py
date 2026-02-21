from pydantic import BaseModel
from typing import Optional

class OnboardingRequest(BaseModel):
    name: str
    gender: str
    age: int
    date_of_birth: str
    place_of_birth: Optional[str] = None
    birth_time: Optional[str] = None
    rashi: str
    nakshatra: Optional[str] = None
    looking_for: str
