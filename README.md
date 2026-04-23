# FastAPI Calculator

Simple calculator API built with FastAPI.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

If `--reload` fails on your system, run without it:

```bash
uvicorn main:app --port 8001
```

Open docs at `http://127.0.0.1:8000/docs`.

## UI

Open `http://127.0.0.1:8000/` for the web UI (or `http://127.0.0.1:8001/` if you started on port 8001).

## Endpoints (examples)

```bash
curl "http://127.0.0.1:8000/add?a=2&b=3"
curl "http://127.0.0.1:8000/subtract?a=10&b=4"
curl "http://127.0.0.1:8000/multiply?a=6&b=7"
curl "http://127.0.0.1:8000/divide?a=8&b=2"
curl "http://127.0.0.1:8000/health"
```

