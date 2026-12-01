# Mission Control API

A RESTful backend service for flight directors to plan, track, and manage space exploration missions and orbital operations.

---

## Core Features
- **Mission Planning**: Create and manage space missions with destination targets, launch dates, and status tracking.
- **Ownership Isolation**: User-owned missions with strict JWT authentication and authorization controls.
- **Containerized Architecture**: Multi-container Docker Compose deployment running Gunicorn and PostgreSQL.

---

## Clone & Run Instructions (Docker Compose)

### 1. Clone the Repository
```bash
git clone https://github.com/WPratt0211/BE106.git
cd BE106
```

### 2. Configure Environment Variables
Copy the template to create your local `.env` file:
```bash
cp .env.example .env
```
Populate `.env` with your desired configuration:
- `FLASK_CONFIG`: `production` (or `development`)
- `POSTGRES_USER`: Database username
- `POSTGRES_PASSWORD`: Database password
- `POSTGRES_DB`: Database name
- `JWT_SECRET`: Secure 32+ byte secret key for signing tokens
- `JWT_EXPIRATION_MINUTES`: Token lifetime in minutes

> **WARNING**: Never commit `.env` to version control. It contains sensitive credentials and is excluded by `.gitignore`.

### 3. Build and Start the Containers
Start the application and PostgreSQL database in detached mode:
```bash
docker compose up -d --build
```

### 4. Run Database Migrations
Apply the database schema inside the application container:
```bash
docker compose exec web flask db upgrade
```

### 5. Verify Container Status & Health
Check that both services are running and healthy:
```bash
docker compose ps
curl -i http://localhost:8000/health
```

### 6. Verify Authentication and CRUD Workflow
Register a user, log in to obtain a JWT token, and create a mission:
```bash
# 1. Register
curl -i -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "director@example.com", "password": "super-secret-password-123"}'

# 2. Login
TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "director@example.com", "password": "super-secret-password-123"}' | jq -r .token)

# 3. Create Mission
curl -i -X POST http://localhost:8000/missions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Europa Clipper In-Situ",
    "destination": "Europa (Jupiter)",
    "launch_date": "2029-05-15T00:00:00Z",
    "status": "planned"
  }'

# 4. List Missions (Paginated)
curl -i -X GET "http://localhost:8000/missions?page=1&per_page=10" \
  -H "Authorization: Bearer $TOKEN"
```

### 7. Verify Data Persistence Across Restarts
Stop and remove containers without removing volumes, restart the stack, and confirm your data is intact:
```bash
# Stop and remove containers (preserves postgres_data volume)
docker compose down

# Restart stack
docker compose up -d

# Verify mission record persisted
curl -i -X GET http://localhost:8000/missions/1 \
  -H "Authorization: Bearer $TOKEN"
```
