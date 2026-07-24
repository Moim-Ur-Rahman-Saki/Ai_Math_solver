from google import genai
from PIL import Image

from config import GEMINI_API_KEY, GEMINI_MODEL
from ocr.base_engine import BaseOCREngine


class GeminiEngine(BaseOCREngine):

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = GEMINI_MODEL

    def extract_text(self, image_path):

        image = Image.open(image_path)

        prompt = """
You are an OCR engine.

Extract ONLY the mathematical expressions and equations from the image.

Rules:
- Return only mathematical content.
- One equation or expression per line.
- Preserve symbols exactly.
- Do not solve anything.
- Do not explain anything.
- Do not use Markdown.
- If nothing mathematical exists, return an empty string.
"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[image, prompt]
            )

            return response.text.strip() if response.text else ""

        except Exception as e:
            print(f"Gemini OCR Error: {e}")
            return ""