# 1. Start from an official, small Python image
FROM python:3.14-slim

# 2. Python settings that are useful inside containers
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. All following commands run inside /app in the container
WORKDIR /app

# 4. Install dependencies first (cached unless requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the application code
COPY app ./app

# 6. Don't run as root: create a normal user and switch to it
RUN useradd --create-home appuser
USER appuser

# 7. Document the port and define the start command
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
