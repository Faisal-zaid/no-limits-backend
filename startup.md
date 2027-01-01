# Start commands

## Local
    docker compose up -d --build

## Render (Docker runtime)
Leave the Docker Command empty. The image runs migrations, seeds and starts.

## Render (Python runtime)
    alembic upgrade head && uvicorn app:app --host 0.0.0.0 --port $PORT

Never put `reset_db.py` in a start command: it deletes the whole database.
