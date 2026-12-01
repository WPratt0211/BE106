FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

# Install pinned dependencies before copying app code for optimal layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY . .

EXPOSE 8000

# Run migrations, then start Flask through Gunicorn on 0.0.0.0 using PORT with an 8000 default
CMD ["sh", "-c", "flask --app wsgi:app db upgrade && exec gunicorn --bind 0.0.0.0:${PORT:-8000} wsgi:app"]
