FROM python:3.12-slim-bookworm
COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY apps/api/pyproject.toml apps/api/uv.lock ./apps/api/
RUN uv sync --project apps/api --locked --no-dev --no-install-project --no-cache
ENV PYTHONPATH=/app/apps/api/src PATH="/app/apps/api/.venv/bin:$PATH" EATLOG_MEDIA_ROOT=/app/var/media
RUN mkdir -p /app/var/media && chown 10001:10001 /app/var/media
COPY apps/api/src ./apps/api/src
COPY scripts/migrate_auth.py ./scripts/
COPY database/migrations ./database/migrations
USER 10001:10001
EXPOSE 8000
CMD ["python","-m","uvicorn","eatlog_api.main:app","--host","0.0.0.0","--port","8000"]
