from google import genai

from config import (
    GEMINI_LLM_API_KEY,
    GEMINI_MODEL,
)

from llm.provider import LLMProvider


class GeminiProvider(LLMProvider):

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_LLM_API_KEY,
        )

        self.model = GEMINI_MODEL

    def generate(
        self,
        prompt: str,
    ):

        try:

            response = self.client.models.generate_content(

                model=self.model,

                contents=prompt,

            )

            if response.text:

                return response.text.strip()

            return ""

        except Exception as e:

            print(f"Gemini Error: {e}")

            return ""