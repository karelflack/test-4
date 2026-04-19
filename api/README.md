# test-4 REST API

A minimal Python REST API with two endpoints.

## Stack

- Python 3.12
- FastAPI 0.111+
- Uvicorn (ASGI server)

## Setup

```bash
cd api
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run locally

```bash
uvicorn main:app --reload
```

The server starts on `http://localhost:8000`. Interactive docs are available at `http://localhost:8000/docs`.

## Endpoints

### GET /health

Returns a fixed health status. Always responds `200 OK`.

```
GET /health
```

**Response:**
```json
{"status": "ok"}
```

### GET /time

Returns the current UTC timestamp in ISO 8601 format.

```
GET /time
```

**Response:**
```json
{"utc": "2026-04-19T14:32:00.123456+00:00"}
```

## Quick test

```bash
curl http://localhost:8000/health
# {"status":"ok"}

curl http://localhost:8000/time
# {"utc":"2026-04-19T14:32:00.123456+00:00"}
```
