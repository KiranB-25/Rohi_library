# Rohi Library API

A Book Management REST API built with **Python, Django, and Django REST Framework**.

This project demonstrates REST API development using Django REST Framework, including CRUD operations, data validation, search, filtering, and handling HTTP requests and responses.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Features

- Create, retrieve, update, and delete books.
- Retrieve a single book using its ID.
- Search books by title.
- Filter books based on availability.
- View library statistics.
- Validate book prices and published years.
- Handle errors such as duplicate ISBNs, missing fields, and invalid data.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/books/` | Retrieve all books |
| POST | `/api/books/` | Add a new book |
| GET | `/api/books/<id>/` | Retrieve a single book |
| PUT | `/api/books/<id>/` | Update all editable fields |
| PATCH | `/api/books/<id>/` | Update selected fields |
| DELETE | `/api/books/<id>/` | Delete a book |
| GET | `/api/books/stats/` | Retrieve library statistics |

### Search and Filtering

Books can be searched and filtered using query parameters.

**Search by title:**

```text
/api/books/?search=django
```

**Show available books:**

```text
/api/books/?available=true
```

**Show unavailable books:**

```text
/api/books/?available=false
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd config
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/api/books/
```

## API Testing

Postman was used to test the API endpoints.

The Postman collection includes 14 saved requests covering CRUD operations, search, filtering, validation errors, and unsupported requests.

## Key Learning Areas

- REST API development with Django REST Framework.
- Models and serializers.
- Serializer-level data validation.
- HTTP methods: GET, POST, PUT, PATCH, and DELETE.
- HTTP status codes and error handling.
- Query parameters for search and filtering.
- API testing with Postman.
- Version control using Git and GitHub.

## Project Structure

```text
config/
│
├── books/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── .gitignore
├── manage.py
└── requirements.txt
```

---

**Project:** Rohi Library API  
**Purpose:** Practical implementation and learning of REST API development using Django REST Framework.
