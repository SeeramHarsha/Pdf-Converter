import os
import logging
from typing import List, Optional
from PIL import Image
import pytesseract
from pdf2image import convert_from_path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def extract_text(file_path: str, lang: str = 'eng') -> str:
    """
    Extract text from PDF or Image using Tesseract OCR.
    Tesseract is lightweight and fits in 512MB RAM.
    """
    if not os.path.exists(file_path):
        return f"Error: File '{file_path}' not found."

    ext = os.path.splitext(file_path)[1].lower()
    
    # Map 'en' to Tesseract 'eng'
    if lang == 'en':
        lang = 'eng'

    try:
        if ext == '.pdf':
            # Handle PDF
            # On Windows, we still try to look for local poppler
            poppler_path = os.path.join(os.getcwd(), 'poppler', 'bin')
            if not os.path.exists(poppler_path):
                poppler_path = os.path.join(os.getcwd(), 'poppler', 'Library', 'bin')
            if not os.path.exists(poppler_path):
                poppler_path = None

            pages = convert_from_path(pdf_path=file_path, dpi=150, poppler_path=poppler_path)
            full_text = []
            for page in pages:
                text = pytesseract.image_to_string(page, lang=lang)
                if text.strip():
                    full_text.append(text.strip())
            # Clean up the text: replace newlines with spaces and remove multiple spaces
            cleaned_text = " ".join(" ".join(full_text).split())
            return cleaned_text

        elif ext in ['.png', '.jpg', '.jpeg', '.webp']:
            # Handle Image
            with Image.open(file_path) as img:
                text = pytesseract.image_to_string(img, lang=lang)
                return " ".join(text.split())
        else:
            return f"Error: Unsupported file format '{ext}'."
            
    except Exception as e:
        logger.error(f"OCR Error: {str(e)}")
        if "tesseract" in str(e).lower():
            return "Error: Tesseract OCR is not installed on the system."
        return f"Error: {str(e)}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(extract_text(sys.argv[1]))
