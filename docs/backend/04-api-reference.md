# 📡 API Reference

## Base URL

```
http://localhost:8000
```

## Authentication

This API uses **JWT tokens** stored in **httpOnly cookies** for security.

- Tokens are automatically sent with each request via cookies
- No need to manually include Authorization headers
- Tokens expire after 30 minutes

## Endpoints

### 🏠 Health & Info

#### GET `/`
Get API information

**Response:**
```json
{
  "message": "FastAPI Auth Boilerplate",
  "docs": "/docs",
  "version": "1.0.0"
}
```

#### GET `/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 🔐 Authentication

#### POST `/auth/register`
Register a new user

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Success Response (201 Created):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "created_at": "2025-11-06T12:34:56.789Z"
}
```

**Error Responses:**
- `400 Bad Request` - Email already registered
- `422 Unprocessable Entity` - Invalid email format or missing fields

**Example (curl):**
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "newuser@example.com",
    "password": "mySecurePass123"
  }'
```

---

#### POST `/auth/login`
Login and receive JWT token in httpOnly cookie

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Success Response (200 OK):**
```json
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Sets Cookie:**
```
Set-Cookie: access_token=<jwt_token>; HttpOnly; SameSite=Lax; Max-Age=1800; Path=/
```

**Error Responses:**
- `401 Unauthorized` - Invalid credentials
- `422 Unprocessable Entity` - Invalid email format or missing fields

**Example (curl):**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "mySecurePass123"
  }' \
  -c cookies.txt  # Save cookies to file
```

---

#### POST `/auth/logout`
Logout and clear authentication cookie

**Success Response (200 OK):**
```json
{
  "message": "Logout successful"
}
```

**Example (curl):**
```bash
curl -X POST http://localhost:8000/auth/logout \
  -b cookies.txt  # Send cookies from file
```

---

#### GET `/auth/me`
Get current authenticated user information

**Requires:** Valid JWT token in cookie

**Success Response (200 OK):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "created_at": "2025-11-06T12:34:56.789Z"
}
```

**Error Responses:**
- `401 Unauthorized` - Not authenticated or token expired

**Example (curl):**
```bash
curl http://localhost:8000/auth/me \
  -b cookies.txt  # Send cookies from file
```

---

## Data Models

### User

```typescript
{
  id: string (UUID)
  email: string (EmailStr)
  created_at: string (ISO 8601 datetime)
}
```

**Notes:**
- `id` is auto-generated UUID
- `email` must be valid email format
- `created_at` is automatically set to current timestamp
- Password is never returned in responses

### UserCreate

```typescript
{
  email: string (EmailStr, required)
  password: string (min 6 characters, required)
}
```

### UserLogin

```typescript
{
  email: string (EmailStr, required)
  password: string (required)
}
```

---

## Error Handling

All errors follow this format:

```json
{
  "detail": "Error message description"
}
```

### Common HTTP Status Codes

- `200 OK` - Success
- `201 Created` - Resource created successfully
- `400 Bad Request` - Business logic error (e.g., email already exists)
- `401 Unauthorized` - Authentication required or failed
- `422 Unprocessable Entity` - Validation error (invalid input)
- `500 Internal Server Error` - Server error

---

## Testing the API

### Using Swagger UI (Recommended)

1. Open http://localhost:8000/docs
2. Click "Try it out" on any endpoint
3. Fill in the required fields
4. Click "Execute"
5. View the response

### Using Postman

1. Import collection from `/docs/postman/`
2. Set base URL to `http://localhost:8000`
3. Enable "Automatically follow redirects"
4. Make sure "Send cookies" is enabled

### Using curl (Examples)

**Complete workflow:**

```bash
# 1. Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "test123"}' \
  | jq  # Pretty print JSON

# 2. Login (save cookies)
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "test123"}' \
  -c cookies.txt \
  | jq

# 3. Get current user (use cookies)
curl http://localhost:8000/auth/me \
  -b cookies.txt \
  | jq

# 4. Logout
curl -X POST http://localhost:8000/auth/logout \
  -b cookies.txt \
  | jq
```

---

## CORS Configuration

The API accepts requests from:
- `http://localhost:3000` (Next.js frontend)
- `http://127.0.0.1:3000`

**Allowed Methods:** GET, POST, PUT, DELETE, OPTIONS, PATCH  
**Credentials:** Enabled (required for cookies)

---

## Security Notes

### Password Requirements
- Minimum 6 characters (enforced by Pydantic)
- Hashed using bcrypt before storage
- Never stored or returned in plain text

### JWT Tokens
- Algorithm: HS256
- Expiration: 30 minutes
- Stored in httpOnly cookie (XSS protection)
- SameSite: Lax (CSRF protection)
- Secure: false in development, should be true in production (HTTPS)

### Rate Limiting
Currently not implemented. Consider adding in production:
- 5 login attempts per minute per IP
- 10 registration attempts per hour per IP

---

## Next Steps

- [Frontend Setup](../frontend/03-setup-guide.md) - Connect the React app
- [Backend Structure](./01-structure.md) - Understand the codebase

---

**Need help?** Check the [Troubleshooting](./03-setup-guide.md#-troubleshooting) section!
