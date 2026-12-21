FROM python:3.12-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/ services/

FROM base AS processor
CMD ["uvicorn","services.processor:app","--host","0.0.0.0","--port","8002"]

FROM base AS stt-fixture
CMD ["uvicorn","services.stt:app","--host","0.0.0.0","--port","8001"]

FROM stt-fixture AS stt
COPY requirements-whisper.txt .
RUN pip install --no-cache-dir -r requirements-whisper.txt
CMD ["uvicorn","services.stt:app","--host","0.0.0.0","--port","8001"]
