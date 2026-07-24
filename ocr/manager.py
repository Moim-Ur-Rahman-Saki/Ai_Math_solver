from ocr.tesseract import TesseractEngine
# from ocr.gemini import GeminiEngine

from ocr.parser import MathParser

engine = TesseractEngine()
# engine = GeminiEngine()

parser = MathParser()


def extract_math_text(image_path):

    raw_text = engine.extract_text(image_path)

    print("\n===== OCR =====")
    print(raw_text)
    print("================\n")

    equations = parser.parse(raw_text)

    return equations