# Simple Dockerfile for FastAPI app
FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .

# Expose port 8000 for FastAPI
EXPOSE 8000

# Run the FastAPI application
CMD ["python", "main.py"]
