# FastAPI Book Management API

A simple CRUD (Create, Read, Update, Delete) API built with FastAPI and SQLite for managing books.

## Features

- RESTful API endpoints for books
- SQLite database with SQLAlchemy ORM
- Validation using Pydantic models
- Automatic OpenAPI documentation
- CORS middleware configuration

## Project Structure

```
demo_proj/
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── book.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── book.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── book.py
│   └── __init__.py
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd demo_proj
```

2. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use: venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
uvicorn main:app --reload
```

The API will be available at http://127.0.0.1:8000.

## API Endpoints

### Books

- `GET /books` - Get all books
- `GET /books/{book_id}` - Get a specific book
- `POST /books` - Create a new book
- `PATCH /books/{book_id}` - Update a book
- `DELETE /books/{book_id}` - Delete a book

## API Documentation

FastAPI provides automatic interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Example Usage

### Create a new book

```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/books/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "description": "A novel about the American Dream",
  "price": 9.99
}'
```

### Get all books

```bash
curl -X 'GET' 'http://127.0.0.1:8000/books/' -H 'accept: application/json'
```

### Get a specific book

```bash
curl -X 'GET' 'http://127.0.0.1:8000/books/1' -H 'accept: application/json'
```

### Update a book

```bash
curl -X 'PATCH' \
  'http://127.0.0.1:8000/books/1' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "price": 12.99
}'
```

### Delete a book

```bash
curl -X 'DELETE' 'http://127.0.0.1:8000/books/1' -H 'accept: application/json'
```