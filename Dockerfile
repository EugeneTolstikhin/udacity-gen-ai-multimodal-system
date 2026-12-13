FROM python:3.12-slim-bookworm
COPY --from=ghcr.io/astral-sh/uv:0.9.5 /uv /usr/local/bin/uv
ENV UV_PROJECT_ENVIRONMENT=/opt/venv PATH="/opt/venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 GRADIO_ANALYTICS_ENABLED=False
WORKDIR /app
COPY --from=mwader/static-ffmpeg:7.1.1 /ffmpeg /ffprobe /usr/local/bin/
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --link-mode=copy && \
    python -c "import scipy.version, phoenix, gradio, fastapi"
COPY README.md ./
COPY multimodal_moderation/ multimodal_moderation/
RUN uv sync --frozen --no-cache
COPY tests/ tests/
COPY evals/ evals/
EXPOSE 6006 8000 7860
CMD ["multimodal-moderation"]
