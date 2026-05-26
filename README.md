# IOT Management System — Authentication Module

A secure, production-ready authentication system built with **Django REST Framework**
and **Simple JWT**, covering user registration, login, logout, protected routes,
and admin APIs.

---

## Tech Stack

- Python 3.x
- Django 4.x
- Django REST Framework
- Simple JWT
- SQLite (development) 

---

## Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/Aakriti582/IOT_Management_System.git
cd IOT_MANAGEMENT_SYSTEM

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install django djangorestframework djangorestframework-simplejwt

# 4. Apply migrations
python manage.py makemigrations authentication
python manage.py migrate

# 5. Create superuser (admin)
python manage.py createsuperuser

# 6. Run the server
python manage.py runserver 8001
```
---

## Features Implemented

### 1. User Registration
- Fields: Full Name, Username, Gmail Address, Password, Confirm Password
- Validates username and email uniqueness
- Only Gmail addresses (`@gmail.com`) accepted
- Strong password enforcement:
  - Minimum 8 characters
  - At least one uppercase letter
  - At least one digit
  - At least one special character
- Passwords are hashed before storing (PBKDF2)
- Returns JWT tokens on successful registration

### 2. Login (Flexible)
- Login using **username** OR **email**
- Secure password verification
- Returns Access Token + Refresh Token on success
- Blocked if account is inactive

### 3. Logout
- Requires valid Bearer token in headers
- Blacklists the refresh token on logout
- Prevents reuse of old tokens

### 4. JWT Authentication
- Access Token — expires in 60 minutes
- Refresh Token — expires in 7 days
- Token rotation enabled (new refresh token on every refresh)
- Blacklisting enabled after rotation
- Stateless — no server-side sessions

### 5. Authentication Middleware
- Intercepts every request before it reaches any view
- Verifies Bearer token from `Authorization` header
- Attaches authenticated user to request
- Returns proper 401/403 JSON error responses
- Exempt routes: `/register/`, `/login/`, `/token/refresh/`, `/admin/`

### 6. Secure Protected Routes

| Route | Method | Permission |
|---|---|---|
| `/api/auth/profile/` | GET, PUT | Authenticated user (own profile) |
| `/api/auth/change-password/` | POST | Authenticated user |
| `/api/auth/dashboard/` | GET | Authenticated user |
| `/api/auth/settings/` | GET | Authenticated user |
| `/api/auth/admin/users/` | GET | Admin only |
| `/api/auth/admin/users/<id>/` | GET, DELETE | Admin only |

### 7. API Validation & Security
- Serializer-level validation on all inputs
- SQL injection protection via Django ORM
- Rate limiting/throttling:
  - Login: 5 attempts/minute
  - Register: 3 attempts/minute
  - Authenticated users: 60 requests/minute, 1000/day
- Custom permission classes:
  - `IsAuthenticatedAndActive`
  - `IsAdminUser`
  - `IsOwnerOrAdmin`

---

## API Reference

### Public Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register new user |
| POST | `/api/auth/login/` | Login with username or email |
| POST | `/api/auth/token/refresh/` | Refresh access token |

### Protected Endpoints (Require Bearer Token)

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/logout/` | Logout and blacklist token |
| GET/PUT | `/api/auth/profile/` | View or update profile |
| POST | `/api/auth/change-password/` | Change password |
| GET | `/api/auth/dashboard/` | User dashboard |
| GET | `/api/auth/settings/` | User settings |

### Admin Endpoints (Require Admin Bearer Token)

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/auth/admin/users/` | List all users |
| GET/DELETE | `/api/auth/admin/users/<id>/` | View or delete a user |

---

## How to Use Bearer Token in Postman

1. Login or Register to get your `access` token
2. In Postman, go to the **Headers** tab
3. Add:
   - Key: `Authorization`
   - Value: `Bearer <your_access_token>`

---

## Security Highlights

- Passwords never stored in plain text
- JWT tokens verified on every request
- Refresh tokens blacklisted after logout
- Rate limiting prevents brute force attacks
- Django ORM prevents SQL injection
- Admin routes fully separated from user routes

---

## Author

Built by [Your Name]  
Project: IOT Management System

