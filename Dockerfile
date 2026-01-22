# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Install system dependencies for PaddleOCR and Poppler
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglx-mesa0 \
    libglib2.0-0 \
    libgomp1 \
    poppler-utils \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir gunicorn

# Pre-download PaddleOCR models to avoid timeouts on first run
# We run a small script to trigger the download of English models
RUN python3 -c "from paddleocr import PaddleOCR; PaddleOCR(lang='en', use_gpu=False)"

# Copy the rest of the application
COPY . .

# Expose the port (Render uses dynamic ports)
EXPOSE 10000

# Run the application with a single worker to save RAM 
# and bind to the port provided by Render
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 1 --timeout 180 flask_app:app"]
