import os
os.environ['FLAGS_use_mkldnn'] = '0'
import sys
import logging
from typing import List, Optional
from PIL import Image
import numpy as np
import paddle
from paddleocr import PaddleOCR
from pdf2image import convert_from_path

# Disable MKLDNN globally before any processing
paddle.set_flags({'FLAGS_use_mkldnn': 0})
# Force CPU device
paddle.set_device('cpu')

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class OCREngine:
    def __init__(self, lang: str = 'en'):
        """
        Initialize PaddleOCR engine.
        """
        # Disable MKLDNN to avoid OneDNN compatibility issues on some Windows systems
        # and explicitly force CPU if no GPU is intended.
        self.ocr = PaddleOCR(
            use_angle_cls=True, 
            lang=lang, 
            show_log=False,
            use_gpu=False,
            enable_mkldnn=False
        )
        logger.info(f"Initialized PaddleOCR with language: {lang} (CPU mode)")

    def process_image(self, image: Image.Image) -> str:
        """
        Process a single image and return extracted text.
        """
        # Convert PIL image to numpy array for PaddleOCR
        img_array = np.array(image.convert('RGB'))
        
        # Run OCR
        result = self.ocr.ocr(img_array, cls=True)
        
        if not result or result[0] is None:
            return ""

        # Extract only text content from the results
        lines = []
        for line in result[0]:
            text = line[1][0] # Index 1 is (text, confidence)
            lines.append(text)
            
        return "\n".join(lines)

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        Convert PDF to images and extract text from each page.
        """
        try:
            # Look for local poppler in the project directory to make it easier for Windows users
            poppler_path = os.path.join(os.getcwd(), 'poppler', 'bin')
            if not os.path.exists(poppler_path):
                # Check for alternative installer structure
                poppler_path = os.path.join(os.getcwd(), 'poppler', 'Library', 'bin')
                
            if not os.path.exists(poppler_path):
                poppler_path = None # Fallback to system PATH
            
            # Convert PDF pages to images
            pages = convert_from_path(pdf_path, dpi=300, poppler_path=poppler_path)
            logger.info(f"Converting {len(pages)} pages from PDF: {pdf_path}")
            
            full_text = []
            for i, page in enumerate(pages):
                logger.info(f"Processing page {i+1}...")
                page_text = self.process_image(page)
                if page_text:
                    full_text.append(page_text)
                
            return "\n\n".join(full_text)
        except Exception as e:
            if "poppler" in str(e).lower():
                logger.error("Poppler not found. Please follow the instructions in README.md to install it.")
                return "Error: Poppler is not installed or not in PATH. Please download Poppler and place it in the 'poppler' folder of this project."
            logger.error(f"Error processing PDF {pdf_path}: {str(e)}")
            raise

    def extract_text_from_image(self, image_path: str) -> str:
        """
        Extract text from an image file.
        """
        try:
            with Image.open(image_path) as img:
                return self.process_image(img)
        except Exception as e:
            logger.error(f"Error processing image {image_path}: {str(e)}")
            raise

def extract_text(file_path: str, lang: str = 'en') -> str:
    """
    Main reusable function for text extraction.
    Supports PDF, PNG, JPG, JPEG.
    """
    if not os.path.exists(file_path):
        return f"Error: File '{file_path}' not found."

    ext = os.path.splitext(file_path)[1].lower()
    engine = OCREngine(lang=lang)

    try:
        if ext == '.pdf':
            return engine.extract_text_from_pdf(file_path)
        elif ext in ['.png', '.jpg', '.jpeg', '.webp']:
            return engine.extract_text_from_image(file_path)
        else:
            return f"Error: Unsupported file format '{ext}'. Please use PDF or an image (PNG/JPG)."
    except Exception as e:
        return f"Error: Failed to process document. {str(e)}"

if __name__ == "__main__":
    # Example Usage
    # You can test by passing a file path as an argument
    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        # Example for Hindi + English: lang='hi'
        # For default English: lang='en'
        print(f"Extracting text from: {test_file}")
        text = extract_text(test_file)
        print("\n--- EXTRACTED CONTENT ---\n")
        print(text)
    else:
        print("Usage: python ocr_engine.py <file_path>")
        print("Example: python ocr_engine.py sample.pdf")
