# article_drf

A Django REST Framework backend for the article management application.

## Features

- CRUD operations for articles
- Image upload support
- Active/inactive article status
- Articles ordered by creation date (newest first)

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Django |
| API | Django REST Framework |
| Database | SQLite (development) |
| Media Storage | Local filesystem |

## Models

### Article

| Field | Type | Description |
|-------|------|-------------|
| id | AutoField | Primary key |
| title | CharField(100) | Article title |
| text | TextField | Article content |
| image | ImageField | Optional image |
| is_active | BooleanField | Published status (default: True) |
| created_at | DateTimeField | Auto-set on creation |

## API Endpoints

| Method | Endpoint               | Description |
|--------|------------------------|-------------|
| GET    | `/articles/`           | List all articles |
| POST   | `/articles/add`        | Create new article |
| GET    | `articles/<id>/`       | Retrieve article |
| PUT    | `articles/update/<id>/` | Update article |
| DELETE | `articles/delete/<id>/` | Delete article |

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/adelghaedi/article_drf.git
cd article_drf
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Apply migrations:
```bash
python manage.py migrate
```

5. Run the development server:
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## CORS

This project uses `django-cors-headers` to allow requests from the Flutter frontend.
Make sure to add your frontend URL to `CORS_ALLOWED_ORIGINS` in `settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:PORT",
]
```

## Frontend

This backend is consumed by a Flutter application.
See [article_flutter](https://github.com/adelghaedi/article_flutter) for the frontend source code.