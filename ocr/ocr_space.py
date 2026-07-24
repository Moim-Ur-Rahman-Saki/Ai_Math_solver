import requests

from config import OCR_SPACE_API_KEY, OCR_SPACE_URL
from ocr.base_engine import BaseOCREngine



class OCRSpaceEngine(BaseOCREngine):

    def __init__(self):
        self.api_key = OCR_SPACE_API_KEY
        self.url = OCR_SPACE_URL

    def extract_text(self, image_path):

        with open(image_path, "rb") as image:

            response = requests.post(

                self.url,

                headers={
                    "apikey": self.api_key
                },

                files={
                    "file": image
                },

                data={
                    "language": "eng",
                    "OCREngine": 3,
                    "detectOrientation": True,
                    "scale": True,
                    "isTable": False
                }

            )

        result = response.json()

        if result.get("ParsedResults"):

            return result["ParsedResults"][0]["ParsedText"]

        return ""