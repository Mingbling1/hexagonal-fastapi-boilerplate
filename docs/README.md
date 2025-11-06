# 🚀 FastAPI + Next.js Authentication Boilerplate# 🚀 FastAPI + Next.js Authentication Boilerplate# FastAPI + Next.js Auth Boilerplate



> **A modern, production-ready authentication system with Hexagonal Architecture (Backend) and Screaming Folders (Frontend)**



## 🎯 What Is This?> **A modern, production-ready authentication system with Hexagonal Architecture (Backend) and Screaming Folders (Frontend)**Boilerplate moderno con FastAPI (Arquitectura Hexagonal) + Next.js (Screaming Architecture).



This is a **complete authentication boilerplate** that combines:

- **FastAPI** (Python) for a fast, async backend

- **Next.js** (TypeScript) for a modern React frontend## 🎯 Why This Stack?## 🚀 Stack

- **PostgreSQL** for reliable data storage

- **JWT tokens** for secure authentication



Perfect for starting new projects or learning modern web development patterns!Imagine you're building a modern web application that needs to be **fast**, **scalable**, **maintainable**, and **secure**. This boilerplate combines the best tools in the ecosystem:**Backend:** FastAPI, SQLAlchemy 2.0 (async), PostgreSQL, JWT, UV  



## ✨ Key Features**Frontend:** Next.js 16, React 19, TypeScript, TanStack Query, Tailwind CSS 4, Shadcn/ui



### 🔐 Authentication System### Backend (FastAPI)

- User registration with email/password

- Secure login with JWT tokens (httpOnly cookies)- ⚡ **FastAPI**: Blazing-fast async Python framework## 📁 Estructura

- Protected routes and middleware

- Logout functionality- 🏗️ **Hexagonal Architecture**: Clean, testable, and maintainable code structure



### 🏗️ Backend (FastAPI)- 🗄️ **PostgreSQL + SQLAlchemy 2.0**: Powerful async ORM with type safety```

- **Hexagonal Architecture** - Clean, testable code organization

- **Async SQLAlchemy 2.0** - High-performance database operations- 🔐 **JWT Authentication**: Secure token-based auth with httpOnly cookiesapps/

- **Alembic migrations** - Easy database schema management

- **UV package manager** - 10-100x faster than pip- 🔄 **Alembic**: Database migrations made easy├── backend/              # FastAPI - Arquitectura Hexagonal

- **Type hints** - Full Python type safety

- 📦 **UV Package Manager**: 10-100x faster than pip│   ├── src/

### 🎨 Frontend (Next.js)

- **Screaming Folders** - Feature-based organization│   │   ├── auth/         # Módulo de autenticación

- **Next.js 15 App Router** - Latest React patterns

- **TanStack Query v5** - Smart data fetching & caching### Frontend (Next.js)│   │   │   ├── domain/           # Lógica de negocio

- **Shadcn/ui** - Beautiful, accessible components

- **Tailwind CSS 4** - Modern utility-first styling- ⚛️ **Next.js 15 + React 19**: Latest with App Router and Server Components│   │   │   ├── application/      # Casos de uso

- **TypeScript 5** - Complete type safety

- 📁 **Screaming Folders**: Feature-based organization for scalability│   │   │   ├── infrastructure/   # DB, servicios externos

## 📚 Documentation

- 🎨 **Tailwind CSS 4**: Utility-first styling with modern features│   │   │   └── presentation/     # API routes

### 📘 Backend Documentation

- 🧩 **Shadcn/ui**: Beautiful, accessible components│   │   └── shared/       # Config, database

1. [**Backend Structure**](./backend/01-structure.md) - Understanding the folder organization

2. [**Hexagonal Architecture**](./backend/02-hexagonal-architecture.md) - Deep dive into the architecture pattern- 🔄 **TanStack Query v5**: Powerful data fetching and caching│   └── pyproject.toml

3. [**Setup Guide**](./backend/03-setup-guide.md) - Step-by-step installation and configuration

4. [**API Reference**](./backend/04-api-reference.md) - Complete API documentation- 📝 **TypeScript 5**: Full type safety across the stack│



### 📗 Frontend Documentation└── storefront/           # Next.js - Screaming Architecture



1. [**Frontend Structure**](./frontend/01-structure.md) - Understanding the screaming folders pattern## 🏗️ High-Level Architecture    ├── app/              # App Router

2. [**Architecture Patterns**](./frontend/02-architecture.md) - Design patterns and best practices

3. [**Setup Guide**](./frontend/03-setup-guide.md) - Step-by-step installation and running    ├── components/       # UI components

4. [**Components Guide**](./frontend/04-components.md) - Shadcn/ui and custom components

```    └── lib/              # Features (auth/, auction/, etc.)

## 🏃 Quick Start

┌─────────────────────────────────────────────────────────┐```

### Prerequisites

- Python 3.13+│                      Frontend (Next.js)                  │

- Node.js 18+

- Docker (for PostgreSQL)│  ┌─────────────────────────────────────────────────┐   │## ⚡ Quick Start



### 1. Clone the Repository│  │  App Router + Server/Client Components          │   │



```bash│  │  TanStack Query + Axios Client                  │   │### 1. Instalar UV (Package Manager)

git clone <your-repo-url>

cd boilerplate-fastapi-nextjs│  └─────────────────────────────────────────────────┘   │

```

└────────────────────┬────────────────────────────────────┘```bash

### 2. Start PostgreSQL

                     │ HTTP/REST + Cookies# Linux/macOS

```bash

docker-compose up -d                     │curl -LsSf https://astral.sh/uv/install.sh | sh

```

┌────────────────────▼────────────────────────────────────┐

### 3. Setup Backend

│                   Backend (FastAPI)                      │# Windows PowerShell

```bash

cd apps/backend│  ┌──────────────────────────────────────────────────┐  │powershell -c "irm https://astral.sh/uv/install.ps1 | iex"



# Install UV (if not installed)│  │           Presentation Layer (Routes)             │  │```

curl -LsSf https://astral.sh/uv/install.sh | sh

│  │  ┌────────────────────────────────────────────┐  │  │

# Install dependencies

uv sync│  │  │      Application Layer (Services)          │  │  │### 1.5. PostgreSQL con Docker



# Run migrations│  │  │  ┌──────────────────────────────────────┐  │  │  │

uv run alembic upgrade head

│  │  │  │    Domain Layer (Models, Schemas)    │  │  │  │```bash

# Start backend

uv run uvicorn src.main:app --reload│  │  │  └──────────────────────────────────────┘  │  │  │# Desde la raíz del proyecto

```

│  │  │  ┌──────────────────────────────────────┐  │  │  │docker-compose up -d

Backend will be at: http://localhost:8000

│  │  │  │ Infrastructure (DB, Repositories)    │  │  │  │

### 4. Setup Frontend

│  │  │  └──────────────────────────────────────┘  │  │  │# La base de datos estará en localhost:5432

```bash

cd apps/frontend│  │  └────────────────────────────────────────────┘  │  │# User: postgres, Password: postgres, DB: auth_db



# Install dependencies│  └──────────────────────────────────────────────────┘  │```

npm install

└────────────────────┬────────────────────────────────────┘

# Create environment file

echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local                     │### 2. Backend Setup



# Start frontend                     ▼

npm run dev

```              ┌─────────────┐```bash



Frontend will be at: http://localhost:3000              │ PostgreSQL  │cd apps/backend



### 5. Test the Application              │  Database   │



1. **Register**: http://localhost:3000/auth/register              └─────────────┘# Crear virtual environment con Python 3.13

2. **Login**: http://localhost:3000/auth/login

3. **Dashboard**: http://localhost:3000/dashboard (protected)```~/.local/bin/uv venv --python 3.13



## 🏗️ Architecture Overview



```## 📚 Documentation Structure# Instalar dependencias

┌─────────────────────────────────────────────────────────────┐

│                      Frontend (Next.js)                     │~/.local/bin/uv pip install -e .

│  ┌──────────────────────────────────────────────────────┐   │

│  │  App Router (app/)                                   │   │This documentation is organized into clear sections for easy learning:

│  │  Components (components/)                            │   │

│  │  Business Logic (lib/)                               │   │# El .env ya está creado con SECRET_KEY generada

│  └──────────────────────────────────────────────────────┘   │

└──────────────────────────┬──────────────────────────────────┘### Backend Documentation# Solo edita DATABASE_URL si es necesario

                           │ HTTP (axios)

                           ▼1. **[Backend Structure](./backend/01-structure.md)** - Understanding the folder organization

┌─────────────────────────────────────────────────────────────┐

│                     Backend (FastAPI)                       │2. **[Hexagonal Architecture](./backend/02-hexagonal-architecture.md)** - Deep dive into the layers# Inicializar base de datos

│  ┌──────────────────────────────────────────────────────┐   │

│  │  Presentation Layer (routes/)                        │   │3. **[Setup Guide](./backend/03-setup-guide.md)** - Step-by-step installation and configurationuv run python -m src.init_db

│  │  Application Layer (services/)                       │   │

│  │  Domain Layer (models/, schemas/)                    │   │4. **[API Reference](./backend/04-api-reference.md)** - Complete endpoint documentation

│  │  Infrastructure Layer (repositories/)                │   │

│  └──────────────────────────────────────────────────────┘   │# Correr servidor CON UV (sin activar venv) 🚀

└──────────────────────────┬──────────────────────────────────┘

                           │ SQLAlchemy### Frontend Documentationuv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

                           ▼

                    ┌──────────────┐1. **[Frontend Structure](./frontend/01-structure.md)** - Understanding the screaming folders

                    │  PostgreSQL  │

                    └──────────────┘2. **[Architecture Patterns](./frontend/02-architecture.md)** - Design patterns and best practices# O usando make

```

3. **[Setup Guide](./frontend/03-setup-guide.md)** - Step-by-step installation and configurationmake dev

## 📁 Project Structure

4. **[Components Guide](./frontend/04-components.md)** - Reusable UI components

```

boilerplate-fastapi-nextjs/# O usando el script

├── apps/

│   ├── backend/              # FastAPI application## 🚀 Quick Startuv run dev

│   │   ├── src/

│   │   │   ├── auth/         # Auth module (Hexagonal)```

│   │   │   │   ├── domain/           # Business logic

│   │   │   │   ├── application/      # Use cases### Prerequisites

│   │   │   │   ├── infrastructure/   # DB implementation

│   │   │   │   └── presentation/     # API routes- Python 3.13+**API Docs:** http://localhost:8000/docs

│   │   │   ├── shared/       # Shared utilities

│   │   │   └── main.py       # App entry point- Node.js 20+

│   │   ├── alembic/          # Database migrations

│   │   └── pyproject.toml    # Dependencies- PostgreSQL 16+### Comandos útiles con UV (sin activar venv):

│   │

│   └── frontend/             # Next.js application- UV package manager

│       ├── app/              # App Router (routes)

│       ├── components/       # React components- Docker (optional, for database)```bash

│       ├── lib/              # Business logic (screaming!)

│       │   ├── auth/         # Auth feature# Desarrollo

│       │   └── shared/       # Shared utilities

│       └── package.json      # Dependencies### 1. Clone & Setup Databaseuv run uvicorn src.main:app --reload --port 8000

│

├── docs/                     # This documentation

├── docker-compose.yml        # PostgreSQL setup

└── README.md```bash# Migraciones

```

# Clone the repositoryuv run alembic revision --autogenerate -m "add users table"

## 🎓 Learning Path

git clone <your-repo>uv run alembic upgrade head

### For Junior Developers

cd boilerplate-fastapi-nextjs

**Start here:**

1. Read [Backend Structure](./backend/01-structure.md) - Understand the folders# Tests

2. Read [Frontend Structure](./frontend/01-structure.md) - Understand the organization

3. Follow [Backend Setup Guide](./backend/03-setup-guide.md) - Get it running# Start PostgreSQL with Dockeruv run pytest

4. Follow [Frontend Setup Guide](./frontend/03-setup-guide.md) - Get it running

docker compose up -d

**Then dive deeper:**

5. Read [Hexagonal Architecture](./backend/02-hexagonal-architecture.md) - Understand the pattern```# Formatear código

6. Read [Frontend Architecture](./frontend/02-architecture.md) - Learn the patterns

7. Read [API Reference](./backend/04-api-reference.md) - Explore the endpointsuv run black src/

8. Read [Components Guide](./frontend/04-components.md) - Build UI components

### 2. Backend Setup

### For Senior Developers

# O usa make/just para comandos más cortos

1. **Architecture** - Review hexagonal backend and screaming folders frontend

2. **API** - Check [API Reference](./backend/04-api-reference.md)```bashmake dev           # Iniciar servidor

3. **Setup** - Quick start guides for [backend](./backend/03-setup-guide.md) and [frontend](./frontend/03-setup-guide.md)

4. **Customization** - Extend the patterns to your needscd apps/backendmake db-migrate MESSAGE='add column'



## 🛠️ Technology Stackmake test



### Backend# Install dependencies with UV (super fast!)```

- **FastAPI** 0.115+ - Modern async web framework

- **SQLAlchemy** 2.0.35+ - Async ORMuv sync

- **PostgreSQL** 16 - Relational database

- **Alembic** 1.17+ - Database migrations### Configurar VS Code

- **Pydantic** 2.10+ - Data validation

- **Python** 3.13+ - Programming language# Run migrations

- **UV** - Fast package manager

uv run alembic upgrade headEl proyecto incluye configuración en `.vscode/settings.json` que:

### Frontend

- **Next.js** 15 - React framework- Usa el intérprete de `.venv/bin/python`

- **React** 19 - UI library

- **TypeScript** 5 - Type safety# Start the server- Configura Pylance para resolver imports correctamente

- **TanStack Query** v5 - Data fetching

- **Tailwind CSS** 4 - Stylinguv run uvicorn src.main:app --reload- Habilita formateo automático con Black

- **Shadcn/ui** - Component library

- **React Hook Form** - Form management```

- **Zod** - Schema validation

**Si ves errores de imports:** Presiona `Ctrl+Shift+P` → "Python: Select Interpreter" → Selecciona `/apps/backend/.venv/bin/python`

## 🔒 Security Features

Backend runs at: `http://localhost:8000`  

- ✅ Password hashing with bcrypt

- ✅ JWT tokens with httpOnly cookies (prevents XSS)API Docs: `http://localhost:8000/docs`### 3. Frontend Setup

- ✅ CORS configuration

- ✅ Protected routes with middleware

- ✅ Type-safe API contracts

- ✅ Input validation (Pydantic + Zod)### 3. Frontend Setup```bash



## 🚀 Production Deploymentcd apps/storefront



### Backend```bash

```bash

# Build and run with Dockercd apps/frontend# Instalar dependencias

docker build -t backend .

docker run -p 8000:8000 backendnpm install



# Or use Gunicorn# Install dependencies

gunicorn src.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker

```npm install# Crear .env.local



### Frontendecho "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

```bash

# Build for production# Start development server

npm run build

npm run dev# Correr dev server

# Start production server

npm start```npm run dev



# Or deploy to Vercel```

vercel deploy

```Frontend runs at: `http://localhost:3000`



## 🤝 Contributing**App:** http://localhost:3001



This is a boilerplate template. Feel free to:## ✨ What's Included?

- Fork and customize for your projects

- Report issues or suggest improvements## 🔐 Autenticación

- Share your customizations with the community

### Authentication Features

## 📄 License

- ✅ User registration with email validation### Flujo JWT

MIT License - Use it for personal or commercial projects!

- ✅ Secure login with JWT tokens

## 🙏 Acknowledgments

- ✅ HttpOnly cookies for token storage1. **Registro:** POST `/auth/register` → Crear usuario

- FastAPI community for the amazing framework

- Next.js team for the cutting-edge React framework- ✅ Automatic token refresh2. **Login:** POST `/auth/login` → Retorna `access_token` (30 min) + `refresh_token` (7 días)

- Shadcn for the beautiful component library

- TanStack Query for making data fetching a breeze- ✅ Protected routes and middleware3. **Rutas protegidas:** Agregar header `Authorization: Bearer <access_token>`



---- ✅ User profile management4. **Refresh:** POST `/auth/refresh` → Nuevo access_token



**Happy coding! 🎉**



Built with ❤️ by developers, for developers.### Code Quality### Ejemplo de uso


- ✅ Full TypeScript type safety

- ✅ Async/await throughout```bash

- ✅ Clean architecture patterns# Registrar usuario

- ✅ Separation of concernscurl -X POST http://localhost:8000/auth/register \

- ✅ Easy to test and extend  -H "Content-Type: application/json" \

  -d '{"email":"user@example.com","username":"john","password":"Pass123!"}'

### Developer Experience

- ✅ Hot reload on both frontend and backend# Login

- ✅ Auto-generated API documentation (FastAPI Swagger)curl -X POST http://localhost:8000/auth/login \

- ✅ Type-safe database queries (SQLAlchemy 2.0)  -H "Content-Type: application/json" \

- ✅ Modern UI components (Shadcn)  -d '{"email":"user@example.com","password":"Pass123!"}'

- ✅ Dark mode support

# Perfil (requiere token)

## 🌟 Why This Architecture?curl http://localhost:8000/auth/me \

  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

### Hexagonal Architecture (Backend)```

**Problem:** Tightly coupled code becomes hard to test and modify.  

**Solution:** Separate business logic from external dependencies (DB, APIs, UI).## 📦 Comandos UV



**Benefits:**```bash

- 🧪 Easy to unit test (mock dependencies)# SIN NECESIDAD DE ACTIVAR VENV 🎉

- 🔄 Swap implementations (e.g., PostgreSQL → MongoDB)

- 📈 Scale different layers independently# Correr servidor

- 🛡️ Protect core business logicuv run uvicorn src.main:app --reload --port 8000



### Screaming Folders (Frontend)# Usar scripts definidos en pyproject.toml

**Problem:** Generic folder names (components/, utils/) don't tell you what the app does.  uv run dev     # Desarrollo con auto-reload

**Solution:** Organize by features and use cases that "scream" their purpose.uv run start   # Producción



**Benefits:**# Correr cualquier comando Python

- 👀 Immediate understanding of app featuresuv run python script.py

- 🎯 Easy to locate related codeuv run pytest

- 📦 Natural code splitting and lazy loadinguv run alembic upgrade head

- 🤝 Team collaboration on featuresuv run black src/



## 📖 Learn More# Instalar paquete

uv pip install nombre-paquete

Start with the structure documentation to understand how the codebase is organized:

- [Backend Structure](./backend/01-structure.md)# Listar paquetes

- [Frontend Structure](./frontend/01-structure.md)uv pip list



Then dive into the architecture concepts:# O usa Makefile para comandos más cortos

- [Hexagonal Architecture Explained](./backend/02-hexagonal-architecture.md)make dev       # = uv run uvicorn src.main:app --reload

- [Frontend Architecture Patterns](./frontend/02-architecture.md)make test      # = uv run pytest

make format    # = uv run black src/

## 🤝 Contributingmake db-migrate MESSAGE='descripcion'

```

This is a boilerplate template. Feel free to:

- Fork and customize for your needs## 🏗️ Arquitecturas

- Report issues or suggestions

- Share improvements with the community### Backend: Hexagonal (Ports & Adapters)



## 📝 License- **Domain:** Entidades, lógica de negocio pura

- **Application:** Casos de uso, orquestación

MIT License - Use it however you want!- **Infrastructure:** Implementaciones (DB, APIs externas)

- **Presentation:** Controllers, DTOs, validación

---

### Frontend: Screaming (Feature-based)

**Built with ❤️ for the developer community**

```
lib/
├── auth/        # Todo sobre autenticación
│   ├── api.ts       # API calls
│   ├── hooks.ts     # React hooks
│   └── types.ts     # TypeScript types
└── shared/      # Utilidades compartidas
```

## 📚 Más Info

- Ver `docs/SETUP.md` para instalación detallada
- Ver `docs/API.md` para referencia completa de API
