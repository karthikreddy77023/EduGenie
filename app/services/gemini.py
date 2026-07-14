"""Gemini integration."""
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from google import genai
from app.config import Settings

class GeminiService:
    """Generate learning content using Google's Gemini API."""
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = genai.Client(api_key=settings.gemini_api_key) if settings.gemini_api_key else None

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=6), retry=retry_if_exception_type(Exception), reraise=True)
    def generate(self, prompt: str) -> str:
        """Return generated text or an actionable configuration error."""
        if not self.client:
            raise ValueError("Gemini is not configured. Add GEMINI_API_KEY to .env and restart the server.")
        response = self.client.models.generate_content(model=self.settings.gemini_model, contents=prompt)
        if not response.text:
            raise RuntimeError("Gemini returned an empty response. Please try again.")
        return response.text
