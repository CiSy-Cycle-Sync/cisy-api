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
│   │   ├── inbound/                # driving
│   │   └── outbound/               # driven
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
- App Health check: `GET http://localhost:8000/api/v1/health`
- Db Health check: `GET http://localhost:8000/api/v1/health/db`

### Endpoints
All paths start with `/api/v1`. Dates are always `yyyy-MM-dd`.

| Method | Path | Query | Body | Response |
|---|---|---|---|---|
| GET | `/health` | – | – | `200 {"status": "ok"}` |
| GET | `/health/db` | – | – | `200 {"status": "ok", "database": "ok"}` / `503` |
| GET | `/period-days` | `from` (optional), `to` (optional) | – | `200 [{"date": "2026-12-14"}, ...]` |
| PUT | `/period-days/{yyyy-MM-dd}` | – | – | `204` |
| DELETE | `/period-days/{yyyy-MM-dd}` | – | – | `204` |
| GET | `/cycle-stats` | `today` (required), `cycles` (optional) | – | `200 {"lastPeriodStart": "2026-12-13", "averageCycleLength": 29, "averagePeriodLength": 5, "cycleCount": 6, "periodCount": 6}` |

**Auth:** every `/period-days`, `/cycle-stats` and `/users/me` request needs a Clerk session token in the header `Authorization: Bearer <token>`, otherwise `401`. The backend verifies the token (RS256, issuer, expiry) and uses its `sub` claim as the user ID. Set `CLERK_ISSUER` and `CLERK_JWKS_URL` in `.env`.

**`GET /period-days`**
- Returns only the days of the user, sorted by date (oldest first).
- `from` and `to` are inclusive and can be used alone or together, e.g. `?from=2026-12-01&to=2026-12-31`.
- `from` after `to` → `400`. Invalid date → `422`.

**`PUT /period-days/{yyyy-MM-dd}`**
- Marks the day. Sending the same day twice changes nothing.
- Future days are allowed.

**`DELETE /period-days/{yyyy-MM-dd}`**
- Removes the day. Deleting a missing day is not an error.

Example:
```bash
TOKEN=<clerk-session-token>
curl -X PUT    -H "Authorization: Bearer $TOKEN" http://localhost:8000/api/v1/period-days/2026-12-14
curl           -H "Authorization: Bearer $TOKEN" "http://localhost:8000/api/v1/period-days?from=2026-12-01"
curl -X DELETE -H "Authorization: Bearer $TOKEN" http://localhost:8000/api/v1/period-days/2026-12-14
```

## Database migrations (Alembic)
- Alembic creates and changes the database tables. Every change is a file in `alembic/versions/`.
- Migrations run automatically when the `api` container starts (`alembic upgrade head`).
- After changing a model in `app/adapters/outbound/persistence/models.py`, create a new migration:
```bash
docker compose exec api alembic revision --autogenerate -m "describe change"
```
- Check the generated file in `alembic/versions/`, then restart the container.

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
To test Postgress database. Start docker, then:
```bash
docker compose exec db psql -U cisy -d cisy
```
- `psql`: Postgres command-line client
- `-U`: user
- `-d`: database name
## Run locally without Docker
``` bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

alembic upgrade head
uvicorn app.main:app --reload
```

