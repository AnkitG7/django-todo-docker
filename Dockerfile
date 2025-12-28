# -------------------------------
# Base image (Python 3.11)
# -------------------------------
FROM python:3.11-slim

# -------------------------------
# Environment variables
# -------------------------------
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# -------------------------------
# Set working directory
# -------------------------------
WORKDIR /app

# -------------------------------
# Install dependencies first
# -------------------------------
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# -------------------------------
# Copy project files
# -------------------------------
COPY . .

# -------------------------------
# Expose Django port
# -------------------------------
EXPOSE 8000

# -------------------------------
# Start Django server
# -------------------------------
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
