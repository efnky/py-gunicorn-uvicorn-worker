# py-gunicorn-uvicorn-worker

FastAPI (ASGI) served by **gunicorn with the UvicornWorker** class
(`-k uvicorn.workers.UvicornWorker`), via a Procfile.

## Expected on deploy
**Should work.** This is the production-standard way to run an ASGI app under
gunicorn's process manager. The Procfile defines the start command; gunicorn +
UvicornWorker boots FastAPI. Should build and serve.

## Run
```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
gunicorn main:app -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```
