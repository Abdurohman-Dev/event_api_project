# 🎟️ Event Management & Ticket Booking API

A robust, production-ready RESTful API built with Django and Django REST Framework (DRF) for managing events, ticket bookings, organizer analytics, and user profiles.

## 🌐 Live Demo & Documentation
* **Live API URL:** https://event-management-api-1rwy.onrender.com/api/
* **Interactive Swagger Docs:** https://event-management-api-1rwy.onrender.com/api/docs/

## ✨ Key Features
* **User Authentication & Profiles:** Custom registration with automatic `UserProfile` creation and JWT/Token auth support.
* **Role-Based Access Control (RBAC):** Custom permissions (`IsOrganizer`) ensuring only Organizers/Admins can create/edit events and view analytics, while users manage their own bookings.
* **Event Management:** Full CRUD operations for events with category filtering, location search, and date/price ordering.
* **Smart Ticket Booking System:**
  * Real-time ticket availability checks & custom field validations.
  * Nested serialization (`EventSummarySerializer`) for sleek response payloads.
* **Organizer Sales & Event Analytics:** Dedicated analytics endpoint (`GET /api/analytics/`) providing real-time metrics on total events, confirmed tickets sold, total revenue, and remaining ticket inventory.
* **Database Optimization:** Optimized querysets using `select_related` to eliminate N+1 database performance hits.
* **Pagination & Filtering:** Standardized pagination (5 items/page) with `DjangoFilterBackend`, `SearchFilter`, and `OrderingFilter`.
* **Automated Testing & OpenAPI Docs:** Comprehensive `pytest` test suite covering bookings, events, permissions, and analytics, paired with `drf-spectacular` Swagger documentation.

## 🛠 Tech Stack
* **Backend:** Python 3.x, Django 5.x/6.x, Django REST Framework (DRF)
* **Database:** SQLite (Development) / PostgreSQL-ready
* **Filtering, Auth & Docs:** `django-filter`, `djangorestframework-simplejwt`, `drf-spectacular`, `pytest`
* **Deployment & WSGI:** Render, Gunicorn

## 🔗 API Endpoints

| Method | Endpoint | Description | Permission |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/register/` | Register a new user | Public |
| `GET` / `POST` | `/api/events/` | List all events (with search/filter) / Create Event | Admin/Organizer |
| `GET` / `PUT` / `DELETE` | `/api/events/<id>/` | Event detail, update, delete | Organizer Only |
| `GET` / `POST` | `/api/bookings/` | List user bookings / Book tickets | Authenticated |
| `PUT` | `/api/bookings/<id>/cancel/` | Cancel a booking | Booking Owner |
| `POST` | `/api/events/<id>/book/` | Quick book ticket for event | Authenticated |
| `GET` | `/api/events/my-events/` | List events hosted by logged-in user | Authenticated |
| `GET` | `/api/bookings/my-bookings/` | List bookings made by logged-in user | Authenticated |
| `GET` / `PUT` | `/api/profile/` | Manage user profile | Owner |
| `GET` | `/api/analytics/` | Get organizer event, ticket sales, and revenue analytics | Organizer Only |