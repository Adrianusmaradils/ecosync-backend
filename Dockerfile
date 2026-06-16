FROM python:3.10-slim

WORKDIR /code

# Jalankan instalasi library langsung di sini untuk bypass requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir fastapi uvicorn pydantic sqlalchemy psycopg2-binary

# Salin folder aplikasi utama
COPY ./app /code/app

EXPOSE 8000