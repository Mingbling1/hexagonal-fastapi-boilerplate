<div align="center">

![Hexagonal FastAPI Boilerplate](./docs/assets/hexagonal-fastapi-boilerplate-logo.png)

# 🚀 Hexagonal FastAPI Boilerplate

### _Because after hundreds of boilerplates, I realized what you really need is architecture that scales_

[![Python](https://img.shields.io/badge/Python-3.13+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-00a393?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

[Documentation](./docs) · [Quick Start](#-quick-start) · [Architecture](#-why-hexagonal)

</div>

---

## 📖 The Story Behind This Boilerplate

Look, I'll be honest with you. I've seen **hundreds** of FastAPI boilerplates. Some great, others... well, let's just say "functional". They all promise the same thing: *"Start fast, scale later"*.

But here's the problem: **later never comes prepared**.

I worked on a project that started with 3 endpoints. Simple. Clean. *"We don't need complex architecture"*, they said.

Six months later we had:
- 47 endpoints mixed in a single file
- Business logic inside routers
- Switching from PostgreSQL to MongoDB was a **3-week nightmare**
- Tests? Haha, good luck mocking that

**That day I decided my next boilerplate would be different.**

Not one that "works". One that **scales without pain**. One that when your startup explodes (and I hope it does 🚀), your code doesn't explode with it.

**That's why: Hexagonal Architecture.**

---

## 🎯 What Is This?

This is a **FastAPI authentication boilerplate** designed with Hexagonal Architecture (Ports & Adapters). It's not just code that works, it's code that:

✅ **Adapts** - Switch databases without rewriting everything  
✅ **Tests** - Unit tests without spinning up Docker  
✅ **Scales** - Add features without breaking existing code  
✅ **Makes Sense** - Your future self will thank you  

### 🔥 Features

- 🔐 **Complete authentication system** (register, login, JWT)
- 🏗️ **Hexagonal Architecture** - True separation of concerns
- ⚡ **FastAPI 0.115+** - Native async/await, blazing speed
- 🗄️ **SQLAlchemy 2.0 (async)** - Modern ORM with type hints
- 🔄 **Alembic** - Professional database migrations
- 📦 **UV Package Manager** - 10-100x faster than pip
- 🐳 **Docker Compose** - PostgreSQL ready in 1 command
- 📝 **Type Hints everywhere** - TypeScript-level type safety
- 🧪 **Testable** - Architecture designed for testing
- 📚 **Extensive documentation** - Step-by-step guides

---

## 🏛️ Why Hexagonal?

### The Problem with Traditional MVC

```python
# ❌ What we DON'T want
@router.post("/users")
def create_user(user: UserCreate, db: Session):
    # Business logic mixed with router
    if User.query.filter_by(email=user.email).first():
        raise HTTPException(400)
    
    # Direct database access
    db_user = User(email=user.email, password=hash(user.password))
    db.add(db_user)
    db.commit()
    
    # What if we want to send an email? Put it here too?
    send_welcome_email(user.email)  # 😰
```

**Result:** Coupled code, impossible to test, changing DB = rewriting everything.

### The Hexagonal Solution

```python
# ✅ What we DO want
@router.post("/users")
def create_user(user: UserCreate, service: AuthService):
    # Router only handles HTTP
    return service.register_user(user)

# Service with PURE business logic
class AuthService:
    def register_user(self, data: UserCreate) -> User:
        # Uses interfaces, not concrete implementations
        if self.user_repo.exists(data.email):
            raise UserAlreadyExists()
        return self.user_repo.create(data)

# Repository - You can swap it without touching anything else
class SQLUserRepository:  # Or MongoUserRepository, or RedisUserRepository
    def create(self, data: UserCreate) -> User:
        # PostgreSQL-specific implementation
        ...
```

**Result:** Testable, flexible, scalable. Changing DB means changing 1 class, not 40 files.

---

## 🏗️ 4-Layer Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                  🌐 Presentation Layer                      │
│              (FastAPI Routes - HTTP Handler)                │
│  "I only receive requests and return responses"            │
└────────────────────────┬────────────────────────────────────┘
                         │ Calls
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  🧠 Application Layer                       │
│             (Services - Business Logic)                     │
│  "This is where your real business logic lives"            │
└────────────────────────┬────────────────────────────────────┘
                         │ Uses
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   💎 Domain Layer                           │
│            (Models, Schemas, Interfaces)                    │
│  "Business rules that never change"                         │
└────────────────────────┬────────────────────────────────────┘
                         │ Implemented by
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                🔧 Infrastructure Layer                      │
│        (Database, External APIs, File System)               │
│  "Technical details that CAN change"                        │
└─────────────────────────────────────────────────────────────┘
```

**Example flow:** User registers  
1. **Presentation:** `POST /auth/register` receives JSON  
2. **Application:** `AuthService.register()` validates unique email  
3. **Domain:** `User` model defines user rules  
4. **Infrastructure:** `UserRepository` saves to PostgreSQL  

---

## 📦 Tech Stack

### Backend
| Technology | Version | Why? |
|------------|---------|------|
| **Python** | 3.13+ | Improved type hints, performance |
| **FastAPI** | 0.115+ | Native async, automatic validation |
| **SQLAlchemy** | 2.0.35+ | Async ORM, type-safe queries |
| **PostgreSQL** | 16 | JSONB support, better performance |
| **Alembic** | 1.17+ | Versioned migrations |
| **Pydantic** | 2.10+ | Serious data validation |
| **UV** | Latest | Package manager 10-100x faster |

### DevOps
- 🐳 **Docker Compose** - Local database in seconds
- 🔧 **Alembic** - Version control for your schema
- 📝 **Python Type Hints** - Fewer bugs, better autocomplete

---

## 🚀 Quick Start

### Prerequisites
```bash
# Python 3.13+ and Docker
python --version  # >= 3.13
docker --version  # any recent version
```

### Setup in 3 Commands

```bash
# 1. Clone the repo
git clone https://github.com/Mingbling1/hexagonal-fastapi-boilerplate.git
cd hexagonal-fastapi-boilerplate

# 2. Start PostgreSQL
docker-compose up -d

# 3. Install and run backend
cd apps/backend
curl -LsSf https://astral.sh/uv/install.sh | sh  # Install UV
uv sync                                           # Install dependencies
uv run alembic upgrade head                       # Run migrations
uv run uvicorn src.main:app --reload              # 🚀 Server at http://localhost:8000
```

**Done!** Your API is running. Now try:
- **Docs:** http://localhost:8000/docs
- **Health check:** http://localhost:8000/health

---

## 📚 Complete Documentation

This isn't your typical 2-paragraph documentation. It's **real education**:

### 📘 Backend Guides
1. [**Project Structure**](./docs/backend/01-structure.md) - What goes where and why
2. [**Hexagonal Architecture**](./docs/backend/02-hexagonal-architecture.md) - Deep dive with real examples
3. [**Setup Guide**](./docs/backend/03-setup-guide.md) - Step-by-step with troubleshooting
4. [**API Reference**](./docs/backend/04-api-reference.md) - All endpoints documented

### 🎓 Learning Path
- **Junior Developer?** Start with [Structure](./docs/backend/01-structure.md) and [Setup](./docs/backend/03-setup-guide.md)
- **Mid-Level?** Read [Hexagonal Architecture](./docs/backend/02-hexagonal-architecture.md)
- **Senior?** Review [API Reference](./docs/backend/04-api-reference.md) and customize

---

## 🧪 Testing

```bash
# Run tests (when you add them)
uv run pytest

# With coverage
uv run pytest --cov=src --cov-report=html
```

**The Hexagonal Advantage:** You can mock `UserRepository` without spinning up PostgreSQL. Tests in milliseconds, not seconds.

---

## 🗂️ Project Structure

```
hexagonal-fastapi-boilerplate/
├── apps/
│   └── backend/                    # FastAPI App
│       ├── src/
│       │   ├── auth/               # 🔐 Authentication module
│       │   │   ├── domain/         # 💎 Models, Schemas, Interfaces
│       │   │   ├── application/    # 🧠 Business Logic (Services)
│       │   │   ├── infrastructure/ # 🔧 DB Implementation
│       │   │   └── presentation/   # 🌐 API Routes
│       │   ├── shared/             # Global configuration
│       │   │   ├── config.py
│       │   │   └── database.py
│       │   └── main.py             # Entry point
│       ├── alembic/                # Database migrations
│       └── pyproject.toml          # Dependencies (UV)
├── docs/                           # 📚 Extensive documentation
│   ├── assets/                     # Images and resources
│   └── backend/                    # Step-by-step guides
├── docker-compose.yml              # PostgreSQL setup
├── LICENSE                         # MIT License
└── README.md                       # ← You are here
```

---

## 🔐 Available Endpoints

### Authentication
```bash
# Register user
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepass123"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepass123"}'

# Get current user (requires authentication)
curl -X GET http://localhost:8000/auth/me \
  -H "Cookie: access_token=your_jwt_token"

# Logout
curl -X POST http://localhost:8000/auth/logout
```

**See more:** [Complete API Reference](./docs/backend/04-api-reference.md)

---

## 🛠️ Useful Commands

```bash
# Development
uv run uvicorn src.main:app --reload         # Server with hot-reload
uv run alembic revision --autogenerate -m "" # New migration
uv run alembic upgrade head                  # Apply migrations

# Database
docker-compose up -d                         # Start PostgreSQL
docker-compose down                          # Stop PostgreSQL
docker-compose logs -f                       # View logs

# Production
uv run gunicorn src.main:app --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

---

## 🎯 Next Steps

After installing:

1. **Explore endpoints** at http://localhost:8000/docs
2. **Read the documentation** in [./docs](./docs)
3. **Add your first module** following the same structure as `auth/`
4. **Customize** for your project

### Ideas to Extend
- 📧 Email verification
- 🔑 Password reset
- 👥 Roles and permissions
- 📸 File uploads
- 💳 Stripe/PayPal integration
- 🔔 Notification system

Each of these is **super easy** to add with hexagonal architecture. Just create a new module following the pattern.

---

## 🤝 Contributing

This project is designed to be:
- 📖 **Educational** - Learn best practices
- 🚀 **Productive** - Start real projects
- 🛠️ **Extensible** - Customize without breaking anything

Feel free to:
- 🐛 Report bugs
- 💡 Suggest improvements
- 🔀 Fork for your project
- ⭐ Star if it helped you

---

## 📄 License

MIT License - Use it for personal, commercial, or any projects.

See [LICENSE](./LICENSE) for details.

---

## 🙏 Acknowledgments

To all developers who learn and share:
- FastAPI team for creating an incredible framework
- Python community for best practices
- You, for wanting to learn serious architecture

---

## 💬 Contact & Community

- 🐛 Issues: [GitHub Issues](https://github.com/Mingbling1/hexagonal-fastapi-boilerplate/issues)
- 💡 Discussions: [GitHub Discussions](https://github.com/Mingbling1/hexagonal-fastapi-boilerplate/discussions)
- ⭐ Stars: If it helped you, leave a star!

---

<div align="center">

**Made with ❤️ by developers who suffer from scalability**

_"The best code is the one you don't have to rewrite in 6 months"_

[![Star History](https://img.shields.io/github/stars/Mingbling1/hexagonal-fastapi-boilerplate?style=social)](https://github.com/Mingbling1/hexagonal-fastapi-boilerplate)

</div>
