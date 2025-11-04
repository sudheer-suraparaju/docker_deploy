# Base Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy your app and dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Expose Flask's default port
EXPOSE 5000

# Run Flask
CMD ["python", "app.py"]
