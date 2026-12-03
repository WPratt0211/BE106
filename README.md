# Mission Control API

Flask API for planning and tracking space missions. Each mission belongs to a user account protected with JWT auth, running with Gunicorn and Postgres in Docker Compose.

## Setup and Run (Docker Compose)

1. Clone the repo:
```bash
git clone https://github.com/WPratt0211/BE106.git
cd BE106
```

2. Copy `.env.example` to `.env` and fill in your values:
```bash
cp .env.example .env
```
Required variables:
- `FLASK_CONFIG` (`production` or `development`)
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DB`
- `JWT_SECRET` (use a random 32+ char string)
- `JWT_EXPIRATION_MINUTES`

Do not commit `.env` to git (it is in `.gitignore`).

3. Build and start the containers:
```bash
docker compose up -d --build
```

4. Run database migrations:
```bash
docker compose exec web flask db upgrade
```

5. Check container status and health:
```bash
docker compose ps
curl -i http://localhost:8000/health
```

6. Test register, login, and missions:
```bash
# register
curl -i -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "director@example.com", "password": "super-secret-password-123"}'

# login
TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "director@example.com", "password": "super-secret-password-123"}' | jq -r .token)

# create mission
curl -i -X POST http://localhost:8000/missions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Europa Clipper In-Situ",
    "destination": "Europa (Jupiter)",
    "launch_date": "2029-05-15T00:00:00Z",
    "status": "planned"
  }'

# list missions
curl -i -X GET "http://localhost:8000/missions?page=1&per_page=10" \
  -H "Authorization: Bearer $TOKEN"
```

7. Check data persistence across restarts:
```bash
# stop containers (keeps postgres_data volume)
docker compose down

# start back up
docker compose up -d

# verify mission is still there
curl -i -X GET http://localhost:8000/missions/1 \
  -H "Authorization: Bearer $TOKEN"
```
