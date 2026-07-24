import pytesseract
from PIL import Image, ImageOps

from ocr.base_engine import BaseOCREngine

pytesseract.pytesseract.tesseract_cmd = r"D:\tesseract\tesseract.exe"


class TesseractEngine(BaseOCREngine):

    def extract_text(self, image_path):

        image = Image.open(image_path)

        # Grayscale
        image = ImageOps.grayscale(image)

        # 2x Resize
        image = image.resize(
            (image.width * 2, image.height * 2)
        )

        text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--oem 3 --psm 12"
        )

        return text.strip()