# 🏗️ Backend Structure - Understanding the Organization

## 📁 Folder Structure Overview

```
apps/backend/
├── alembic/                    # Database migrations
│   ├── versions/              # Migration files (auto-generated)
│   └── env.py                 # Alembic configuration
├── src/                       # Source code
│   ├── main.py               # Application entry point
│   ├── auth/                 # Authentication module (Hexagonal Architecture)
│   │   ├── application/      # Use cases and business logic
│   │   │   ├── ports/       # Interfaces (contracts)
│   │   │   └── services/    # Application services
│   │   ├── domain/          # Core business entities
│   │   │   ├── models/      # Database models
│   │   │   └── schemas/     # Pydantic validation schemas
│   │   ├── infrastructure/  # External dependencies
│   │   │   └── repositories/ # Database access layer
│   │   └── presentation/    # API layer
│   │       └── routes/      # FastAPI endpoints
│   └── shared/              # Shared utilities (isolated)
│       ├── config.py        # Configuration settings
│       └── database.py      # Database connection
├── pyproject.toml            # Python dependencies (UV)
└── alembic.ini              # Alembic settings
```

## 🎯 Key Principles

### 1. **Modular by Feature**
Each feature (like `auth`) is a self-contained module with its own layers.

```
auth/
├── application/   ← Business logic
├── domain/        ← Core entities
├── infrastructure/ ← External services
└── presentation/  ← API endpoints
```

### 2. **Dependency Flow**
Dependencies flow **inward** toward the domain:

```
Presentation → Application → Domain
                    ↓
              Infrastructure
```

**Rule:** Domain and Application layers should **never** import from Infrastructure or Presentation.

### 3. **Shared Utilities are Isolated**
The `shared/` folder contains utilities used across modules but remains separate:

```python
# ✅ Any module can import from shared
from src.shared.database import get_db
from src.shared.config import settings

# ❌ Shared should NOT import from features
# This keeps shared utilities reusable
```

## 📂 Detailed Breakdown

### `main.py` - Application Entry Point

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.auth.presentation.routes.auth_routes import router as auth_router

# Create the FastAPI app
app = FastAPI(
    title="FastAPI Auth Boilerplate",
    description="Clean architecture authentication API",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(CORSMiddleware, ...)

# Register feature routers
app.include_router(auth_router)
```

**Purpose:** 
- Initialize the FastAPI application
- Configure middleware (CORS, etc.)
- Register all feature routers

### `auth/` Module (Hexagonal Architecture)

This is where the **magic** happens. Let's explore each layer:

#### 1. **Domain Layer** (`domain/`)
The **core** of your business logic. No dependencies on frameworks or databases.

```
domain/
├── models/
│   └── user.py          # SQLAlchemy User model
└── schemas/
    └── auth_schemas.py   # Pydantic validation schemas
```

**What goes here:**
- Database models (entities)
- Validation schemas (DTOs - Data Transfer Objects)
- Business entities and value objects

**Example:**
```python
# domain/models/user.py
class User(Base):
    __tablename__ = "users"
    id = Column(UUID, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
```

#### 2. **Application Layer** (`application/`)
Contains **use cases** - what your app can do.

```
application/
├── ports/              # Interfaces (contracts)
│   └── user_repository.py
└── services/
    └── auth_service.py  # Business logic
```

**What goes here:**
- Application services (coordinating use cases)
- Port interfaces (abstract contracts)
- Business workflows

**Example:**
```python
# application/services/auth_service.py
class AuthService:
    def __init__(self, user_repository: UserRepositoryPort):
        self.user_repository = user_repository
    
    async def register_user(self, data: UserCreate) -> User:
        # Hash password
        # Check if user exists
        # Create user
        pass
```

#### 3. **Infrastructure Layer** (`infrastructure/`)
Implements the **technical details** - databases, external APIs, file systems.

```
infrastructure/
└── repositories/
    └── user_repository.py  # Concrete DB implementation
```

**What goes here:**
- Repository implementations (database access)
- External API clients
- File storage handlers
- Third-party integrations

**Example:**
```python
# infrastructure/repositories/user_repository.py
class UserRepository(UserRepositoryPort):
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()
```

#### 4. **Presentation Layer** (`presentation/`)
The **API interface** - HTTP endpoints, request/response handling.

```
presentation/
└── routes/
    └── auth_routes.py   # FastAPI endpoints
```

**What goes here:**
- FastAPI routers and endpoints
- Request validation
- Response formatting
- HTTP-specific logic

**Example:**
```python
# presentation/routes/auth_routes.py
@router.post("/register", response_model=UserResponse)
async def register(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    return await auth_service.register_user(user_data)
```

### `shared/` - Isolated Utilities

```
shared/
├── config.py       # Application configuration
└── database.py     # Database connection setup
```

**Why isolated?**
- **Reusable:** Multiple features can use these utilities
- **No dependencies:** Doesn't import from feature modules
- **Single Responsibility:** Each utility has one clear purpose

**Example:**
```python
# shared/config.py
class Settings(BaseSettings):
    database_url: str
    secret_key: str
    frontend_url: str

settings = Settings()
```

## 🔍 Real-World Example: User Registration Flow

Let's trace a registration request through all layers:

```
1. HTTP Request
   ↓
2. Presentation Layer (routes/auth_routes.py)
   - Receives POST /auth/register
   - Validates input with Pydantic schema
   ↓
3. Application Layer (services/auth_service.py)
   - Hashes the password
   - Checks if email already exists
   - Coordinates the registration workflow
   ↓
4. Infrastructure Layer (repositories/user_repository.py)
   - Executes SQL queries
   - Saves user to PostgreSQL
   ↓
5. Response flows back up
   - Repository returns User model
   - Service returns User to route
   - Route converts to UserResponse schema
   - HTTP response sent to client
```

## ✅ Best Practices

### DO ✅
- Keep each layer focused on its responsibility
- Use dependency injection (FastAPI `Depends`)
- Define interfaces (Ports) for repositories
- Keep domain logic framework-agnostic
- Write tests for each layer independently

### DON'T ❌
- Don't import Infrastructure in Domain or Application
- Don't put business logic in routes
- Don't access the database directly from routes
- Don't create circular dependencies between modules
- Don't mix different concerns in one file

## 🎓 Why This Structure?

### For Junior Developers
- **Clear separation:** Each folder has one job
- **Easy to find code:** Looking for auth logic? Check `auth/`
- **Safe to modify:** Change one layer without breaking others

### For Senior Developers
- **Testable:** Mock dependencies easily
- **Scalable:** Add new features without touching existing code
- **Maintainable:** Clear boundaries prevent spaghetti code
- **Future-proof:** Swap databases or frameworks with minimal changes

## 📚 Next Steps

Now that you understand the structure, dive deeper into:
- [Hexagonal Architecture Explained](./02-hexagonal-architecture.md) - Learn the "why" behind each layer
- [Setup Guide](./03-setup-guide.md) - Get the backend running locally

---

**Remember:** Good architecture is about making future changes **easy**, not about being clever. Keep it simple, keep it clean! 🚀
