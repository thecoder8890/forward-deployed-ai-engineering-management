# syntax=docker/dockerfile:1
# Minimal non-root container for the Meridian Retail Bank Dispute Assistant service.
# Note: Docker build/run is verified manually on a Docker-capable host; local unit
# tests and rollback rehearsal run directly with Python 3 stdlib.

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app

# Copy only runtime artifacts needed by the service (no credentials, no dev caches)
COPY shared/data/policy_chunks.json /app/shared/data/policy_chunks.json
COPY shared/data/cases.json /app/shared/data/cases.json
COPY modules/04-foundation-models-to-production/src/ /app/modules/04-foundation-models-to-production/src/
COPY modules/05-agentic-workflows/src/ /app/modules/05-agentic-workflows/src/
COPY modules/06-cloud-deployment-and-production/src/ /app/modules/06-cloud-deployment-and-production/src/
COPY modules/06-cloud-deployment-and-production/deliverables/release-manifest.json /app/release-manifest.json

RUN useradd --create-home --shell /usr/sbin/nologin appuser && \
    chown -R appuser:appuser /app

USER appuser
EXPOSE 8080

HEALTHCHECK --interval=15s --timeout=3s --start-period=5s --retries=3 \
    CMD python3 -c "import http.client, sys; c = http.client.HTTPConnection('127.0.0.1', 8080, timeout=2); c.request('GET', '/healthz'); r = c.getresponse(); sys.exit(0 if r.status == 200 else 1)"

ENTRYPOINT ["python3", "/app/modules/06-cloud-deployment-and-production/src/service.py"]
