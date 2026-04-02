# Library Management System API

A REST API for managing library books, members, and borrow transactions built with FastAPI, SQLAlchemy, and MySQL.

## Tech Stack

- **Backend**: Python, FastAPI
- **Database**: MySQL, SQLAlchemy ORM
- **Migration**: Alembic
- **Validation**: Pydantic v2
- **Server**: Uvicorn
- **Testing**: Pytest, HTTPX

## Project Structure

```
library-management-api/
├── app/
│   ├── main.py                  # FastAPI application entry point
│   ├── api/
│   │   └── v1/
│   │       ├── api.py           # API v1 router aggregator
│   │       └── endpoints/
│   │           ├── books.py     # Book endpoints
│   │           ├── members.py   # Member endpoints
│   │           └── transactions.py  # Borrow/Return endpoints
│   ├── core/
│   │   └── config.py            # App settings (pydantic-settings)
│   ├── crud/
│   │   ├── book.py              # Book CRUD operations
│   │   ├── member.py            # Member CRUD operations
│   │   └── transaction.py       # Transaction CRUD operations
│   ├── db/
│   │   ├── base_class.py        # SQLAlchemy declarative base
│   │   └── session.py           # Database session & dependency
│   ├── models/
│   │   ├── book.py              # Book, Category, Author, BookCopy models
│   │   ├── member.py            # Member model
│   │   └── transaction.py       # BorrowTransaction model
│   └── schemas/
│       ├── book.py              # Book Pydantic schemas
│       ├── member.py            # Member Pydantic schemas
│       └── transaction.py       # Transaction Pydantic schemas
├── tests/
│   ├── conftest.py              # Pytest fixtures & test DB setup
│   ├── test_books.py            # Book endpoint tests
│   ├── test_members.py          # Member endpoint tests
│   └── test_transactions.py     # Borrow/Return tests
├── docs/
│   ├── ERDiagram.pdf            # Entity Relationship Diagram
│   ├── Data_Dictionary_Library.pdf
│   └── library.sql              # Database schema SQL
├── requirements.txt             # Pinned Python dependencies
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── run.sh                       # Script to run the server (Linux/Mac)
└── README.md                    # This file
```

## Setup Instructions

1. **Install Python** (version 3.10 or higher)

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Configure database**
   - Create a MySQL database named `librarydb`
   - Run the SQL schema: `mysql -u root -p librarydb < docs/library.sql`
   - Copy `.env.example` to `.env` and update with your database credentials:
     ```bash
     cp .env.example .env
     ```

6. **Run the server**
```bash
uvicorn app.main:app --reload
```

7. **Run tests**
```bash
pytest tests/ -v
```

## API Endpoints

All endpoints are prefixed with `/api/v1`.

### Books
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/books` | Get all books |
| GET | `/api/v1/books/{book_id}` | Get book details with copies |

### Members
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/members` | Create a new member |
| GET | `/api/v1/members` | Get all members |

### Transactions
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/transactions/borrow` | Borrow a book |
| POST | `/api/v1/transactions/return/{transaction_id}` | Return a borrowed book |

## Example curl Requests

### Create a Member
```bash
curl -X POST "http://localhost:8000/api/v1/members" \
  -H "Content-Type: application/json" \
  -d '{
    "FullName": "John Doe",
    "Address": "123 Main St",
    "Phone": "0812345678",
    "Email": "john@example.com"
  }'
```

### Get All Books
```bash
curl -X GET "http://localhost:8000/api/v1/books"
```

### Borrow a Book
```bash
curl -X POST "http://localhost:8000/api/v1/transactions/borrow" \
  -H "Content-Type: application/json" \
  -d '{
    "member_id": 1,
    "copy_id": 1
  }'
```

### Return a Book
```bash
curl -X POST "http://localhost:8000/api/v1/transactions/return/1"
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs (Interactive — try out API calls directly)
- **ReDoc**: http://localhost:8000/redoc (Read-only documentation)

## Notes

- Book status `'ว่าง'` means available for borrowing
- Book status `'ถูกยืม'` means the book is currently borrowed
- Due date is automatically set to 7 days from borrow date
- Overdue fine is 10 THB per day
