# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Install system dependencies: Poppler (for PDFs) and Tesseract (for OCR)
RUN apt-get update && apt-get install -y \
    poppler-utils \
    tesseract-ocr \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Render/Cloud Run use dynamic ports
EXPOSE 10000

# Run with Gunicorn
# --timeout 0 disables gunicorn's internal timeout to let the platform handle it
# --workers 1 --threads 4 is more stable for CPU-heavy tasks like OCR
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 1 --threads 4 --timeout 0 flask_app:app"]
