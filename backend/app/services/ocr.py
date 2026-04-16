import pytesseract
from PIL import Image

def extract_text(file_path):
    try:
        image = Image.open(file_path)

        # Convert to grayscale (better OCR)
        image = image.convert("L")

        text = pytesseract.image_to_string(image, lang="eng")

        return text.strip()

    except Exception:
        return ""