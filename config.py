from dotenv import load_dotenv
import os

load_dotenv()

SUPPORTED_FORMATS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tiff",
    ".webp"
)

# OCR.space
OCR_SPACE_API_KEY = os.getenv("OCR_SPACE_API_KEY")
OCR_SPACE_URL = "https://api.ocr.space/parse/image"

# Gemini OCR
GEMINI_OCR_API_KEY = os.getenv(
    "GEMINI_OCR_API_KEY"
)

# Gemini LLM
GEMINI_LLM_API_KEY = os.getenv(
    "GEMINI_LLM_API_KEY"
)

# Model
GEMINI_MODEL = "models/gemini-flash-latest"

# Output Mode

DEMO_MODE = False

# Debug Mode
DEBUG_MODE = False