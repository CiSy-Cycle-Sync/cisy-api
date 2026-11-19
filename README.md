# CiSy API
Backend for the CiSy Cycle App.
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
- API docs: `http://localhost:8000/docs`
- Our first endpoint is a simple `GET /api/v1/name` as prove of concept.

# Getting Started
Create local environment file:
```bash
cp .env.example .env # Change credentials for real Server
```
## Run with Docker (recommended)
```bash
docker compose up --build
```
- Code changes in `app/` are applied automatically. Rebuild only after changing `requirements.txt` or the `Dockerfile`.
- Stop with `Ctrl`+`C`
To delete the database:
```bash
docker compose down -v
```
## Run locally without Docker
``` bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload
```

