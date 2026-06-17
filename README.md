# PRODIGY_BD_03

## JWT Authentication & Authorization

This project implements authentication and authorization using JSON Web Tokens (JWT) as part of the Backend Web Development Internship at Prodigy InfoTech.

Users can register, log in, obtain JWT tokens, access protected routes, and use role-based permissions.

## Features

* User Registration
* User Login
* JWT Authentication
* Access Token
* Refresh Token
* Protected Routes
* User Profile Endpoint
* Role-Based Access Control (RBAC)
* Admin-Only Endpoints
* Password Hashing
* PostgreSQL Integration
* Swagger Documentation

## Technologies Used

* Python
* Django
* Django REST Framework
* PostgreSQL
* SimpleJWT
* drf-spectacular

## Authentication Flow

1. Register a user.
2. Login using username and password.
3. Receive Access and Refresh Tokens.
4. Include Access Token in Authorization header.
5. Access protected endpoints.

Example:

Authorization: Bearer <access_token>

## Endpoints

POST /api/auth/register/

POST /api/auth/login/

POST /api/auth/refresh/

GET /api/auth/profile/

GET /api/auth/admin-dashboard/

## Run Server

```bash
python manage.py runserver
```

## API Documentation

Swagger UI:

/api/docs/

## Author

Abdennour Lachab
