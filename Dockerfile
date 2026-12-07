FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==23.0.0

COPY src/ .

EXPOSE 5000

# One worker: bookings are kept in memory, so extra processes would not share them.
# Hosts such as Render pass the port in $PORT; locally it falls back to 5000.
CMD ["sh", "-c", "gunicorn --workers 1 --bind 0.0.0.0:${PORT:-5000} app:app"]
