# Cisy-Api
## Architecuture
- We use a strict hexagonal architecture to devide the core business logic from the external systems, this provides easy maintainability and keep a clear strukture for the backend.
- The file system will look like this:
```
cisy-api/
├── app/
│   ├── domain/
│   │   ├── models/
│   │   ├── services/
│   │   └── exceptions/
│   │
│   ├── application/
│   │   ├── dtos/
│   │   └── use_cases/
│   │
│   ├── ports/
│   │
│   ├── adapters/
│   │   ├── inbound/                # driving
│   │   │   └── api/
│   │   └── outbound/               # driven
│   │       └── persistence/
│   │
│   └── config/
│
├── tests/
│   ├── unit/
│   └── integration/
│
└── alembic/
```
- Wrong imports could later be found with `import-linter`.
## API
- We use FastAPI as easy Api for our flutter app.
- Our first endpoint is a simple `GET /api/v1/name` as prove of concept.

# Getting Started
- Start docker container
```bash
docker build -t cisy-api .
docker run --rm -p 8000:8000 cisy-api
# When code chances
docker build
```
- Run locally
``` bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Start FastAPI from repo root
fastapi dev app/main.py
```

