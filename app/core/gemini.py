
from google import genai
from app.core.config import settings

# Create a reusable Gemini client
client = genai.Client(api_key=settings.GEMINI_API_KEY)

# Helper function (replaces model.generate_content)
def generate_content(prompt: str, model: str = "gemini-3-flash-preview"):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response
