# PaddleOCR System for PDF & Images

A clean and efficient OCR system built using Python and PaddleOCR. This system supports both multi-page scanned PDFs and common image formats (PNG, JPG, WebP), extracting text line-by-line while maintaining accuracy with orientation detection.

## Features
- **Multi-Format Support**: Process `.pdf`, `.png`, `.jpg`, `.jpeg`, and `.webp`.
- **Advanced Accuracy**: Uses `use_angle_cls=True` to handle rotated texts.
- **Multi-Language**: Pre-configured for English (`en`), with easy support for Indian languages like Hindi (`hi`), Telugu (`te`), etc.
- **API Ready**: Includes a Flask server template for quick deployment.

## Prerequisites

### 1. Python Environment
Ensure you have Python 3.8+ installed.

### 2. Poppler (Required for PDF processing)
`pdf2image` depends on Poppler to convert PDF pages into images.
- **Windows**: 
  1. Download the latest binary from [poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases/).
  2. Extract it and add the `bin` folder to your System PATH.
- **Linux (Ubuntu/Debian)**: `sudo apt-get install poppler-utils`
- **Mac**: `brew install poppler`

## Installation

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

2. (Optional) If you have a GPU, install the GPU version of PaddlePaddle for faster processing:
   ```bash
   pip install paddlepaddle-gpu
   ```

## Usage

### Simple Python Function
Import the `extract_text` function into your own script:

```python
from ocr_engine import extract_text

# For English
text = extract_text("document.pdf")

# For Hindi + English
text = extract_text("document.jpg", lang="hi")

print(text)
```

### Running the CLI
Run the engine directly from the terminal:
```bash
python ocr_engine.py sample.pdf
```

### Testing the system
We've included a test script that generates a sample document and runs OCR:
```bash
python test_ocr.py
```

### Running the API
To start the Flask server:
```bash
python flask_app.py
```
Send a POST request to `http://localhost:5000/ocr` with the file in the `file` field.

## Project Structure
- `ocr_engine.py`: Core logic and reusable extraction function.
- `flask_app.py`: Web API wrapper for the OCR engine.
- `requirements.txt`: Python dependencies.
- `test_ocr.py`: Utility script to verify installation.
