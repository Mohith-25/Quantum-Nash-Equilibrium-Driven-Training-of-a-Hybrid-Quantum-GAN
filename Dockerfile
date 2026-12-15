# QNE-GAN risk service. Build after training (or after importing a results bundle):
#   docker compose up --build        API on :8000 (docs at /docs), dashboard on :8501
FROM python:3.11-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
RUN pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt requirements.lock ./
RUN grep -v '^torch==' requirements.lock | pip install -r /dev/stdin
COPY pyproject.toml README.md ./
COPY qnegan/ qnegan/
COPY app/ app/
COPY configs/ configs/
COPY predictions/ predictions/
RUN pip install --no-deps -e .
RUN useradd --create-home --uid 1000 qne && chown -R qne /app
USER qne

FROM base AS api
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8000/v1/health')"
CMD ["uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000"]

FROM base AS dashboard
EXPOSE 8501
CMD ["streamlit", "run", "app/dashboard.py", "--server.port", "8501", "--server.address", "0.0.0.0", "--server.headless", "true"]
