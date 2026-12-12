# Schlankes offizielles Python-Image, feste Version für reproduzierbare Builds
FROM python:3.12-slim

# Logs sofort ausgeben (wichtig für docker logs / kubectl logs)
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Dateien kopieren
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code kopieren
COPY . .

USER appuser

# Nur Dokumentation: auf diesem Port lauscht die App
EXPOSE 8000

# 0.0.0.0 = auf allen Netzwerkschnittstellen des Containers lauschen
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
