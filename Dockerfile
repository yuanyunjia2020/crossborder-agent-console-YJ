FROM python:3.11-slim

WORKDIR /app
COPY . .

ENV PYTHONUNBUFFERED=1 \
    LLM_MODE=mock \
    HOST=0.0.0.0 \
    PORT=8000

EXPOSE 8000
CMD ["python", "-m", "src.server"]
