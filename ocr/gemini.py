from google import genai
from PIL import Image

from config import GEMINI_OCR_API_KEY, GEMINI_MODEL
from ocr.base_engine import BaseOCREngine


class GeminiEngine(BaseOCREngine):

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_OCR_API_KEY
        )

        self.model = GEMINI_MODEL

    def extract_text(self, image_path):

        image = Image.open(image_path)

        prompt = """
You are an expert OCR engine specialized in mathematics.

Extract ONLY the mathematical expressions from the image.

IMPORTANT:
Return expressions in SymPy-compatible syntax.

Examples:

∫ x² dx
→ integrate(x^2, x)

∫ e^(x²) dx
→ integrate(exp(x^2), x)

∫ e^(2x²) dx
→ integrate(exp(2*x^2), x)

d/dx(x³+2x)
→ diff(x^3 + 2*x, x)

d/dx(sin(x²))
→ diff(sin(x^2), x)

x² + 5x + 6 = 0
→ x^2 + 5*x + 6 = 0

2x + y = 8
x − y = 1

→
2*x + y = 8
x - y = 1

Rules:

- Return ONLY mathematical expressions.
- One expression or equation per line.
- Do NOT use LaTeX.
- Do NOT use Markdown.
- Do NOT explain anything.
- Do NOT solve the problem.
- Insert '*' where multiplication is implied (2x → 2*x).
- Use '^' for powers (the application will convert it later).
- Use 'integrate(...)' for integrals.
- Use 'diff(...)' for derivatives.
- Preserve equations exactly.
- If no mathematics exists, return an empty string.
"""

        try:

            response = self.client.models.generate_content(

                model=self.model,

                contents=[image, prompt],

            )

            if response.text:

                return response.text.strip()

            return ""

        except Exception as e:

            print(f"\nGemini OCR Error: {e}")

            return ""