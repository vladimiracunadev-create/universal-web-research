FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock README.md ./
COPY src ./src

RUN uv sync --locked --no-dev --no-editable && useradd --create-home app
ENV PATH="/app/.venv/bin:$PATH"
USER app

EXPOSE 8000

CMD ["uvicorn", "universal_web_research.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
