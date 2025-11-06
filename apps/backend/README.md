# Backend - FastAPI Auth Boilerplate

Arquitectura hexagonal con FastAPI + SQLAlchemy + PostgreSQL.

## 🚀 Quick Start

```bash
# Instalar dependencias
uv pip install -e .

# Iniciar servidor (sin activar venv)
uv run uvicorn src.main:app --reload --port 8000

# O más corto
make dev
```

**API Docs:** http://localhost:8000/docs

## 📋 Comandos Útiles

### Desarrollo

```bash
# Servidor con auto-reload
uv run dev
make dev

# Servidor producción
uv run start
make start
```

### Base de Datos

```bash
# Inicializar
uv run python -m src.init_db
make db-init

# Crear migración
uv run alembic revision --autogenerate -m "descripcion"
make db-migrate MESSAGE='descripcion'

# Aplicar migraciones
uv run alembic upgrade head
make db-upgrade

# Ver historial
uv run alembic history
make db-history
```

### Testing y Calidad

```bash
# Tests
uv run pytest
make test

# Tests con coverage
uv run pytest --cov=src
make test-cov

# Formatear código
uv run black src/
make format

# Linter
uv run ruff check src/
make lint

# Fix automático
uv run ruff check --fix src/
make lint-fix
```

### Utilidades

```bash
# Generar SECRET_KEY
make generate-secret

# Limpiar archivos temporales
make clean

# Ver todos los comandos
make help
```

## 📁 Estructura

```
src/
├── auth/                  # Módulo de autenticación
│   ├── domain/           # Entidades y lógica de negocio
│   ├── application/      # Casos de uso
│   ├── infrastructure/   # Implementaciones (DB, seguridad)
│   └── presentation/     # API routes y schemas
│
├── shared/               # Código compartido
│   ├── config.py        # Configuración
│   └── database.py      # Session manager
│
└── main.py              # FastAPI app
```

## 🔧 Configuración

### Variables de Entorno (.env)

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/auth_db
SECRET_KEY=tu-secret-key-generada
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
FRONTEND_URL=http://localhost:3001
```

### PostgreSQL con Docker

```bash
# Iniciar
docker-compose up -d

# Detener
docker-compose down

# Ver logs
docker-compose logs -f postgres
```

## 🎯 Arquitectura Hexagonal

```
Presentation → Application → Infrastructure
     ↓              ↓              ↓
  Routes      Use Cases      Database
  Schemas     Business       Security
  DTOs        Logic          External APIs
```

**Beneficios:**
- ✅ Lógica de negocio independiente
- ✅ Fácil de testear
- ✅ Cambio de DB sin tocar lógica
- ✅ Código mantenible y escalable

## 📚 Más Info

- [Documentación completa](../../docs/README.md)
- [Setup detallado](../../docs/SETUP.md)
- [API Reference](../../docs/API.md)
