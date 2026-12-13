## Run with Docker Desktop

Use Linux containers and run these PowerShell commands from this directory.
Docker installs Python 3.12, FFmpeg and the locked runtime and test dependencies.
Skip the host installation instructions below.

```powershell
if (!(Test-Path .env)) { Copy-Item env.example .env }
docker compose build
```

Edit the project .env before starting. Set USER_API_KEY to a private nonempty
value and GEMINI_API_KEY to your own key. Keep DEFAULT_GOOGLE_MODEL set.
Remove GOOGLE_GEMINI_BASE_URL for direct Google AI Studio access.
Keep it for Udacity Vocareum. Compose reads .env at runtime only.

```powershell
docker compose up -d --wait
docker compose logs -f app
```

Open [Gradio](http://localhost:7860), [API docs](http://localhost:8000/docs)
or [Phoenix](http://localhost:6006). The health check verifies all three
HTTP services without calling Gemini. The starter still has unfinished
moderation and tracing exercises, so chat and course tests can fail.

Source and tests are mounted from this folder. Run docker compose restart app
after source changes. Run docker compose up -d --build after dependency changes.
For the course commands, replace uv run with docker compose run --rm app.

```powershell
docker compose run --rm app pytest tests/ -vv
docker compose run --rm app python evals/text/test_cases.py
docker compose down
```

Stopping preserves traces and uploaded media in Docker volumes.
