FROM python:3.12.6-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PATH="/home/appuser/.local/bin:${PATH}"

RUN useradd -m -u 10002 appuser
WORKDIR /app

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates tini \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN python3 -m pip install --upgrade pip wheel setuptools \
 && pip3 install --no-cache-dir -r /app/requirements.txt

COPY ./src /app/src

ENV PYTHONPATH=/app/src \
    APP_MODULE=statistics_api.interfaces.interfaces_api:app \
    GUNICORN_WORKERS=2 \
    GUNICORN_THREADS=2 \
    GUNICORN_TIMEOUT=60

USER appuser
EXPOSE 8002
ENTRYPOINT ["tini","--"]
CMD ["gunicorn","-k","uvicorn.workers.UvicornWorker","--bind","0.0.0.0:8002","--workers","2","--threads","2","--timeout","60","statistics_api.interfaces.interfaces_api:app"]
