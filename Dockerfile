# Use Python 3.14 as base image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose any necessary ports (if applicable)
# EXPOSE 8000

# Default command to run the app
CMD ["python", "main.py"]