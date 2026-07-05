FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libmagic1 && \
    rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

RUN mkdir -p uploads

EXPOSE 5000

CMD ["gunicorn", "run:app", "--workers", "4", "--worker-class", "sync", "--timeout", "120", "--bind", "0.0.0.0:5000"]
