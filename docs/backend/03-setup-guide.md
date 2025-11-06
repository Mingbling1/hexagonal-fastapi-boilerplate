# 🚀 Backend Setup Guide - Step by Step

## Prerequisites

Before starting, make sure you have:
- ✅ Python 3.13 or higher
- ✅ PostgreSQL 16 or higher (or Docker)
- ✅ UV package manager ([install guide](https://github.com/astral-sh/uv))

## Step 1: Install UV Package Manager

UV is **10-100x faster** than pip and handles virtual environments automatically.

```bash
# Install UV (Linux/macOS)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify installation
uv --version
```

## Step 2: Start PostgreSQL Database

### Option A: Using Docker (Recommended)

```bash
# From project root
docker compose up -d

# Verify it's running
docker ps
```

### Option B: Local PostgreSQL

```bash
# Create database
createdb auth_db

# Or using psql
psql -U postgres
CREATE DATABASE auth_db;
\q
```

## Step 3: Configure Environment Variables

Create `.env` file in `apps/backend/`:

```bash
cd apps/backend
cat > .env << EOF
# Database
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/auth_db

# JWT Settings
SECRET_KEY=your-super-secret-key-change-in-production-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
FRONTEND_URL=http://localhost:3000

# Environment
ENVIRONMENT=development
EOF
```

## Step 4: Install Dependencies

```bash
# Install all dependencies (UV creates .venv automatically)
uv sync

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate  # Windows
```

**What gets installed:**
- FastAPI 0.115.0+
- SQLAlchemy 2.0.35 (async)
- Alembic 1.17.1 (migrations)
- Uvicorn 0.32.0+ (ASGI server)
- Pydantic 2.9+ (validation)
- Python-Jose (JWT)
- Passlib + Bcrypt (password hashing)
- Asyncpg (PostgreSQL driver)
- Psycopg2-binary (for Alembic migrations)

## Step 5: Run Database Migrations

```bash
# Create initial migration (first time only)
uv run alembic revision --autogenerate -m "Initial migration - Create users table"

# Apply migration
uv run alembic upgrade head

# Verify tables were created
docker exec -it auth_boilerplate_db psql -U postgres -d auth_db -c "\dt"
```

**You should see:**
```
              List of relations
 Schema |      Name       | Type  |  Owner   
--------+-----------------+-------+----------
 public | alembic_version | table | postgres
 public | users           | table | postgres
```

## Step 6: Start the Development Server

```bash
# Start with hot reload
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 7: Test the API

### Using Browser
Open: http://localhost:8000/docs

You'll see **Swagger UI** with all available endpoints!

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# Register a user
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }' \
  -c cookies.txt

# Get current user (using cookie)
curl http://localhost:8000/auth/me -b cookies.txt
```

## 🛠️ Useful Commands

### Alembic (Database Migrations)

```bash
# Check current version
uv run alembic current

# View migration history
uv run alembic history

# Create new migration
uv run alembic revision --autogenerate -m "Add user profile"

# Apply migrations
uv run alembic upgrade head

# Rollback one migration
uv run alembic downgrade -1
```

### Development

```bash
# Run tests (when you add them)
uv run pytest

# Format code
uv run black src/

# Lint code
uv run ruff check src/

# Type checking
uv run mypy src/
```

### Database

```bash
# Access PostgreSQL shell
docker exec -it auth_boilerplate_db psql -U postgres -d auth_db

# View all users
docker exec -it auth_boilerplate_db psql -U postgres -d auth_db -c "SELECT * FROM users;"

# Stop database
docker compose down

# Stop and remove data
docker compose down -v
```

## 🔍 Project Structure Reminder

```
apps/backend/
├── .env                 # ← Environment variables (you created this)
├── .venv/              # ← Virtual environment (UV created this)
├── alembic/            # ← Migrations
│   └── versions/       # ← Migration files
├── src/
│   ├── main.py         # ← Start here to understand the app
│   ├── auth/           # ← Authentication module
│   │   ├── application/
│   │   ├── domain/
│   │   ├── infrastructure/
│   │   └── presentation/
│   └── shared/
│       ├── config.py   # ← Reads from .env
│       └── database.py # ← Database connection
└── pyproject.toml      # ← Dependencies (UV reads this)
```

## 🐛 Troubleshooting

### "No module named 'src'"
```bash
# Make sure you're in the backend directory
cd apps/backend

# Reinstall dependencies
uv sync
```

### "Connection refused" database error
```bash
# Check if PostgreSQL is running
docker ps

# Start it if needed
docker compose up -d

# Check connection
docker exec -it auth_boilerplate_db psql -U postgres -d auth_db -c "SELECT 1;"
```

### "Alembic can't connect to database"
```bash
# Check DATABASE_URL in .env
cat .env | grep DATABASE_URL

# Should be:
# DATABASE_URL=postgresql://postgres:postgres@localhost:5432/auth_db
```

### Port 8000 already in use
```bash
# Find process using port 8000
lsof -i :8000

# Kill it
kill -9 <PID>

# Or use different port
uv run uvicorn src.main:app --reload --port 8001
```

## ✅ Verification Checklist

- [ ] UV installed and working
- [ ] PostgreSQL running (Docker or local)
- [ ] `.env` file created with correct DATABASE_URL
- [ ] Dependencies installed with `uv sync`
- [ ] Migrations applied with `alembic upgrade head`
- [ ] Server running on http://localhost:8000
- [ ] Swagger docs accessible at http://localhost:8000/docs
- [ ] Can register and login a test user

## 🎯 Next Steps

- [API Reference](./04-api-reference.md) - Explore all endpoints
- [Frontend Setup](../frontend/03-setup-guide.md) - Connect the frontend

---

**Pro Tip:** Keep the Swagger docs open while developing - it's auto-generated and always up to date! 📚
