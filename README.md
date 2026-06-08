# Little Lemon Restaurant

A Django REST API backend for the **Little Lemon** Mediterranean restaurant — table bookings, menu management, and JWT authentication.

---

## Tech Stack

| Layer        | Technology                                  |
|--------------|---------------------------------------------|
| Framework    | Django 4.2, Django REST Framework 3.15      |
| Database     | MySQL 8                                     |
| Auth         | JWT via `djangorestframework-simplejwt`     |
| User mgmt    | `djoser`                                    |

---

## Quick Start

```bash
# 1. Clone & enter
git clone https://github.com/abdusattor1999/little-lemon.git
cd little-lemon

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create MySQL database
mysql -u root -e "CREATE DATABASE littlelemon CHARACTER SET utf8mb4;"

# 5. Apply migrations
python manage.py migrate

# 6. Create superuser (optional)
python manage.py createsuperuser

# 7. Run development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to see the homepage.

---

## API Endpoints

All 4 HTTP methods (GET, POST, PUT, DELETE) are supported across the API.

### Menu

| Method   | URL                  | Description                | Auth Required |
|----------|----------------------|----------------------------|---------------|
| `GET`    | `/api/menu/`         | List all menu items        | No            |
| `POST`   | `/api/menu/`         | Create a new menu item     | Yes           |
| `GET`    | `/api/menu/{id}/`    | Retrieve a single item     | No            |
| `PUT`    | `/api/menu/{id}/`    | Update a menu item         | Yes           |
| `DELETE` | `/api/menu/{id}/`    | Delete a menu item         | Yes           |

### Table Booking

| Method   | URL                     | Description                 | Auth Required |
|----------|-------------------------|-----------------------------|---------------|
| `GET`    | `/api/booking/`         | List all bookings           | Yes           |
| `POST`   | `/api/booking/`         | Create a new booking        | Yes           |
| `GET`    | `/api/booking/{id}/`    | Retrieve a single booking   | Yes           |
| `PUT`    | `/api/booking/{id}/`    | Update a booking            | Yes           |
| `DELETE` | `/api/booking/{id}/`    | Delete a booking            | Yes           |

### Authentication (via Djoser + JWT)

| Method | URL                    | Description                        | Auth Required |
|--------|------------------------|------------------------------------|---------------|
| `POST` | `/auth/users/`         | Register a new user                | No            |
| `POST` | `/auth/jwt/create/`    | Login — returns access + refresh   | No            |
| `POST` | `/auth/jwt/refresh/`   | Refresh the access token           | No            |
| `GET`  | `/auth/users/me/`      | Get current user info              | Yes           |

---

## Request / Response Examples

### Register a user
```http
POST /auth/users/
Content-Type: application/json

{
  "username": "mario",
  "password": "SecurePass123!",
  "email": "mario@littlelemon.com"
}
```

### Login — get JWT token
```http
POST /auth/jwt/create/
Content-Type: application/json

{
  "username": "mario",
  "password": "SecurePass123!"
}
```
Response:
```json
{
  "access": "<JWT_ACCESS_TOKEN>",
  "refresh": "<JWT_REFRESH_TOKEN>"
}
```

### Create a menu item (authenticated)
```http
POST /api/menu/
Authorization: Bearer <JWT_ACCESS_TOKEN>
Content-Type: application/json

{
  "name": "Greek Salad",
  "price": "12.99",
  "description": "Fresh tomatoes, olives, feta cheese",
  "inventory": 50
}
```

### Create a booking (authenticated)
```http
POST /api/booking/
Authorization: Bearer <JWT_ACCESS_TOKEN>
Content-Type: application/json

{
  "name": "Mario Rossi",
  "no_of_guests": 4,
  "booking_date": "2025-12-25T19:00:00Z"
}
```

### Update a menu item — PUT
```http
PUT /api/menu/1/
Authorization: Bearer <JWT_ACCESS_TOKEN>
Content-Type: application/json

{
  "name": "Greek Salad",
  "price": "13.99",
  "description": "Updated description",
  "inventory": 45
}
```

### Delete a booking — DELETE
```http
DELETE /api/booking/1/
Authorization: Bearer <JWT_ACCESS_TOKEN>
```

---

## Testing with Insomnia

1. Download [Insomnia](https://insomnia.rest/download)
2. Create a new Collection — **Little Lemon**
3. Add a **POST** request to `/auth/jwt/create/` and save the `access` token
4. In subsequent requests, set **Auth → Bearer Token** to the saved `access` value
5. Test all endpoints from the tables above

---

## Running Unit Tests

```bash
python manage.py test restaurant
```

The test suite covers:
- Menu list (GET) — public access
- Menu create (POST) — with and without authentication
- Menu detail (GET / PUT / DELETE)
- Booking list — unauthenticated vs authenticated
- Booking create — with and without authentication
- User registration via `/auth/users/`
- JWT login and token-based booking access

---

## Database Settings

Configured in `littlelemon/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'littlelemon',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

To use SQLite instead, comment out the MySQL block and uncomment the SQLite block in `settings.py`.

---

## Project Structure

```
little-lemon/
├── littlelemon/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── restaurant/           # Main app
│   ├── models.py         # Menu, Booking models
│   ├── serializers.py
│   ├── views.py          # API views (GET/POST/PUT/DELETE)
│   ├── urls.py
│   ├── tests.py          # Unit tests
│   └── templates/
│       └── restaurant/
│           └── index.html
├── manage.py
├── requirements.txt
└── README.md
```
