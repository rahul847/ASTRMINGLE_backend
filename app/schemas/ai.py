from pydantic import BaseModel
from typing import Literal

class AIAskRequest(BaseModel):
    question: str
    category: Literal[
        "career_guidance",
        "marriage",
        "mantra_suggestion"
    ]
