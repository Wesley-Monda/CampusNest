# CampusNest

CampusNest is a Django web application for student accommodation listings, room browsing, reservations, reviews, and payments.

## Features

- **User Accounts & Roles:** Student and hostel owner registration, authentication, and role-based dashboards (`accounts`).
- **Hostels & Rooms:** Browse hostels and individual rooms, view availability and pricing, and create/update/delete listings for hostel owners (`hostels`).
- **Reservations:** Students can reserve available rooms, and owners can manage reservations (`reservations`).
- **Student Reviews:** Authenticated students can submit ratings and comments on hostels (`reviews`).
- **Payments:** Payment workflows and views (`payments`).

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML5, Bootstrap 5, Bootstrap Icons, custom CSS (`static/css/style.css`) with Fraunces and Source Sans 3 fonts
- **Database:** SQLite (`db.sqlite3` in local development)

## Project Structure

- `config/` — Django project settings, root URLs, and WSGI/ASGI entry points
- `accounts/` — User authentication, profiles, role permissions/mixins, and dashboard views
- `hostels/` — Hostel and room models, forms, views, and URLs
- `reservations/` — Room reservation models, views, and URLs
- `reviews/` — Hostel review models, forms, views, and URLs
- `payments/` — Payment views and templates
- `templates/` — Base layout and app HTML templates
- `static/` — Static assets including custom stylesheets (`static/css/style.css`)

## Local Setup

1. **Clone the repository and enter the project directory:**
   ```bash
   git clone git@github.com:Wesley-Monda/CampusNest.git
   cd CampusNest