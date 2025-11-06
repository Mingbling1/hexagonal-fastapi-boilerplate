# 🏛️ Hexagonal Architecture - Deep Dive

## 🤔 What is Hexagonal Architecture?

Also known as **Ports and Adapters** or **Clean Architecture**, Hexagonal Architecture is a design pattern that:

1. **Protects** your business logic from external changes
2. **Separates** what your app does from how it does it
3. **Enables** easy testing by mocking external dependencies

## 🎯 The Problem It Solves

### Traditional "Layered" Architecture Problem

```
┌─────────────────────┐
│   Controllers       │  ← HTTP routes directly use database
├─────────────────────┤
│   Business Logic    │  ← Mixed with framework code
├─────────────────────┤
│   Database          │  ← Tightly coupled to SQLAlchemy
└─────────────────────┘
```

**Issues:**
- ❌ Can't test business logic without a database
- ❌ Changing databases means rewriting business code
- ❌ Framework updates break everything
- ❌ Hard to understand what the app actually does

### Hexagonal Architecture Solution

```
        ┌──────────────────────────────────┐
        │                                  │
        │         DOMAIN CORE              │
        │    (Business Logic & Rules)      │
        │                                  │
        └────────────┬─────────────────────┘
                     │
        ┌────────────┴─────────────┐
        │                          │
   ┌────▼────┐              ┌─────▼─────┐
   │  PORT   │              │   PORT    │
   │ (Input) │              │  (Output) │
   └────┬────┘              └─────┬─────┘
        │                          │
   ┌────▼────┐              ┌─────▼─────┐
   │ ADAPTER │              │  ADAPTER  │
   │  (API)  │              │    (DB)   │
   └─────────┘              └───────────┘
```

**Benefits:**
- ✅ Business logic has **zero** framework dependencies
- ✅ Swap PostgreSQL for MongoDB? Just change the adapter!
- ✅ Test business logic with simple mocks
- ✅ Clear separation of concerns

## 🏗️ The Four Layers Explained

### 1. **Domain Layer** - The Heart ❤️

**What is it?**  
The pure business logic and entities. No frameworks, no databases, just your business rules.

**Think of it as:**  
The "What" your application does.

**Contains:**
- **Models:** Core business entities (User, Order, Product)
- **Schemas:** Data validation rules (Pydantic)
- **Value Objects:** Immutable business concepts (Email, Money, Address)

**Example:**
```python
# domain/models/user.py
from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from src.shared.database import Base
import uuid

class User(Base):
    """
    Core User entity - represents a user in our system
    NO business logic here, just data structure
    """
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

```python
# domain/schemas/auth_schemas.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    """
    Validation rules for creating a user
    Ensures email is valid and password meets requirements
    """
    email: EmailStr
    password: str  # Will be hashed before saving
```

**Rules:**
- ✅ Use standard Python types (str, int, datetime)
- ✅ Define clear validation rules
- ❌ NO imports from FastAPI, SQLAlchemy sessions, or external APIs
- ❌ NO framework-specific code

### 2. **Application Layer** - The Orchestrator 🎼

**What is it?**  
Coordinates use cases and business workflows. Tells other layers what to do.

**Think of it as:**  
The "How" your application works (the workflows).

**Contains:**
- **Services:** Implement use cases (register user, login user)
- **Ports:** Interfaces/contracts that adapters must implement

**Example:**
```python
# application/ports/user_repository.py
from abc import ABC, abstractmethod
from src.auth.domain.models.user import User

class UserRepositoryPort(ABC):
    """
    Contract that any user repository must implement
    This is an INTERFACE - not implementation!
    """
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """Save a new user to storage"""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> User | None:
        """Find user by email"""
        pass
```

```python
# application/services/auth_service.py
from src.auth.application.ports.user_repository import UserRepositoryPort
from src.auth.domain.schemas.auth_schemas import UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    """
    Contains business workflows for authentication
    Uses the repository PORT, not concrete implementation
    """
    
    def __init__(self, user_repository: UserRepositoryPort):
        self.user_repository = user_repository
    
    async def register_user(self, data: UserCreate) -> User:
        # 1. Check if user already exists
        existing_user = await self.user_repository.get_by_email(data.email)
        if existing_user:
            raise ValueError("Email already registered")
        
        # 2. Hash password (business rule!)
        hashed_password = pwd_context.hash(data.password)
        
        # 3. Create user entity
        new_user = User(
            email=data.email,
            hashed_password=hashed_password
        )
        
        # 4. Save to database
        return await self.user_repository.create(new_user)
```

**Rules:**
- ✅ Define interfaces (Ports) for external dependencies
- ✅ Implement business workflows and use cases
- ✅ Coordinate between domain and infrastructure
- ❌ NO direct database queries
- ❌ NO HTTP request/response handling

### 3. **Infrastructure Layer** - The Adapter 🔌

**What is it?**  
Implements the technical details - how to save data, call APIs, send emails.

**Think of it as:**  
The "With what" your application interacts (databases, APIs, files).

**Contains:**
- **Repositories:** Concrete database implementations
- **API Clients:** External service integrations
- **File Handlers:** Upload/download implementations

**Example:**
```python
# infrastructure/repositories/user_repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.auth.application.ports.user_repository import UserRepositoryPort
from src.auth.domain.models.user import User

class UserRepository(UserRepositoryPort):
    """
    Concrete implementation of UserRepositoryPort
    This one uses PostgreSQL via SQLAlchemy
    
    Could easily be swapped for:
    - MongoDB implementation
    - In-memory implementation (for tests)
    - Redis implementation
    """
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create(self, user: User) -> User:
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
    
    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()
```

**Rules:**
- ✅ Implement PORT interfaces
- ✅ Handle database/API/file operations
- ✅ Use framework-specific code (SQLAlchemy, httpx, etc.)
- ❌ NO business logic here

### 4. **Presentation Layer** - The API Gateway 🚪

**What is it?**  
The entry point for external requests (HTTP, CLI, GraphQL, etc.).

**Think of it as:**  
The "Who" uses your application (web clients, mobile apps, etc.).

**Contains:**
- **Routes:** FastAPI endpoints
- **Request validation:** Pydantic models
- **Response formatting:** HTTP responses

**Example:**
```python
# presentation/routes/auth_routes.py
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.database import get_db
from src.auth.domain.schemas.auth_schemas import UserCreate, UserResponse
from src.auth.infrastructure.repositories.user_repository import UserRepository
from src.auth.application.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])

def get_auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    """
    Dependency injection - creates the service with all dependencies
    """
    user_repository = UserRepository(db)
    return AuthService(user_repository)

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Register a new user
    
    - Validates email format
    - Hashes password
    - Creates user in database
    """
    return await auth_service.register_user(user_data)
```

**Rules:**
- ✅ Handle HTTP-specific logic
- ✅ Validate requests with Pydantic
- ✅ Use dependency injection
- ❌ NO business logic (delegate to Application layer)

## 🔄 The Complete Flow

Let's trace **"Register a new user"** through all layers:

```
┌──────────────────────────────────────────────────────────────┐
│ 1. HTTP POST /auth/register                                  │
│    Body: {"email": "user@example.com", "password": "secret"} │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ 2. PRESENTATION LAYER (auth_routes.py)                       │
│    - Receives request                                         │
│    - Validates with UserCreate schema                        │
│    - Injects AuthService dependency                          │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ 3. APPLICATION LAYER (auth_service.py)                       │
│    - Checks if email already exists (via repository)         │
│    - Hashes password (business rule)                         │
│    - Creates User entity                                     │
│    - Calls repository.create()                               │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ 4. INFRASTRUCTURE LAYER (user_repository.py)                 │
│    - Receives User entity                                    │
│    - Executes INSERT SQL query                               │
│    - Returns saved User with ID                              │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ 5. Response flows back up                                    │
│    - Repository → Service → Route                            │
│    - Route converts User to UserResponse                     │
│    - Returns HTTP 201 with user data                         │
└──────────────────────────────────────────────────────────────┘
```

## 🎯 Why Separate Into 4 Layers?

### Layer Separation Benefits

| Layer            | Can Change Without Affecting...     | Example Change                |
|------------------|-------------------------------------|-------------------------------|
| **Domain**       | Anything!                           | Add new field to User         |
| **Application**  | Presentation, Infrastructure        | Add email verification logic  |
| **Infrastructure**| Domain, Application                | Switch to MongoDB             |
| **Presentation** | All other layers                    | Add GraphQL endpoint          |

### Real-World Scenario: Switching Databases

**With Hexagonal Architecture:**
1. Create `MongoUserRepository` implementing `UserRepositoryPort`
2. Update dependency injection in routes
3. Done! No changes to business logic

**Without Hexagonal Architecture:**
- Rewrite all business logic
- Update every service
- Fix all routes
- Test everything again
- ☠️ Pray nothing breaks

## 🧪 Testing Benefits

```python
# Test AuthService without a database!
class FakeUserRepository(UserRepositoryPort):
    def __init__(self):
        self.users = []
    
    async def create(self, user: User) -> User:
        self.users.append(user)
        return user
    
    async def get_by_email(self, email: str) -> User | None:
        return next((u for u in self.users if u.email == email), None)

# Now test AuthService easily!
def test_register_user():
    fake_repo = FakeUserRepository()
    auth_service = AuthService(fake_repo)
    
    user = await auth_service.register_user(
        UserCreate(email="test@example.com", password="secret")
    )
    
    assert user.email == "test@example.com"
    assert len(fake_repo.users) == 1
```

## 📚 Key Takeaways

1. **Domain** = Business entities and rules (framework-agnostic)
2. **Application** = Use cases and workflows (coordinates everything)
3. **Infrastructure** = Technical implementations (databases, APIs)
4. **Presentation** = External interface (HTTP, CLI, etc.)

**Golden Rule:** Dependencies always point **inward** toward the Domain.

```
Presentation → Application → Domain
                    ↓
              Infrastructure
```

## 🚀 Next Steps

- [Setup Guide](./03-setup-guide.md) - Get the backend running
- [API Reference](./04-api-reference.md) - Explore all endpoints

---

**Remember:** Hexagonal Architecture is about **protecting your business logic** from the chaos of external changes. Think of it as a fortress with controlled entry points! 🏰
