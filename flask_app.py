from flask import Flask, render_template, request, jsonify
from ocr_engine import extract_text
import os
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ocr', methods=['POST'])
def process_ocr():
    """
    Endpoint to upload a file and get extracted text.
    Expected form data: 
    - file: The document or image
    - lang: (Optional) Language code, default 'en'
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    lang = request.form.get('lang', 'en')
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    # Save file temporarily
    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    try:
        text = extract_text(file_path, lang=lang)
        if "Error:" in text:
            return jsonify({"error": text}), 400
            
        return jsonify({
            "filename": file.filename,
            "language": lang,
            "text": text
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        # Cleanup file after processing
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception as cleanup_err:
                print(f"Cleanup error: {cleanup_err}")

if __name__ == '__main__':
    # For development only, we disable the reloader to prevent infinite loops 
    # caused by library files (like torch/paddle) being touched during initialization.
    app.run(debug=True, use_reloader=False, port=5000)
