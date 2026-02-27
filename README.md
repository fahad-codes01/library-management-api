# Library Management System

A REST API for managing library books, members, and borrow transactions built with FastAPI, SQLAlchemy, and MySQL.

## Tech Stack

- **Backend**: Python, FastAPI
- **Database**: MySQL, SQLAlchemy ORM
- **Validation**: Pydantic
- **Server**: Uvicorn

## Project Structure

```
library-management-system/
├── app/
│   ├── main.py           # FastAPI application entry point
│   ├── database.py       # Database configuration and session
│   ├── models.py         # SQLAlchemy ORM models
│   ├── schemas.py        # Pydantic schemas for request/response
│   ├── crud.py           # Database operations
│   └── routers/
│       ├── books.py      # Book endpoints
│       ├── members.py    # Member endpoints
│       └── transactions.py  # Borrow/Return endpoints
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables
├── .gitignore           # Git ignore rules
├── run.sh               # Script to run the server
└── README.md            # This file
```

## Setup Instructions

1. **Install Python** (version 3.8 or higher)

2. **Create virtual environment**
   
```bash
   python -m venv venv
   
```

3. **Activate virtual environment**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

4. **Install dependencies**
   
```
bash
   pip install -r requirements.txt
   
```

5. **Configure database**
   - Create a MySQL database named `librarydb`
   - Run the SQL schema: `mysql -u root -p librarydb < library.sql`
   - Update `.env` file with your database credentials

6. **Run the server**
   
```
bash
   ./run.sh
   
```
   Or:
   
```
bash
   uvicorn app.main:app --reload
   
```

## API Endpoints

### Books
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/books` | Get all books |
| GET | `/books/{book_id}` | Get book details with copies |

### Members
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/members` | Create a new member |
| GET | `/members` | Get all members |

### Transactions
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/borrow` | Borrow a book |
| POST | `/return/{transaction_id}` | Return a borrowed book |

## Example curl Requests

### Create a Member
```
bash
curl -X POST "http://localhost:8000/members" \
  -H "Content-Type: application/json" \
  -d '{
    "FullName": "John Doe",
    "Address": "123 Main St",
    "Phone": "0812345678",
    "Email": "john@example.com"
  }'
```

### Get All Books
```
bash
curl -X GET "http://localhost:8000/books"
```

### Borrow a Book
```
bash
curl -X POST "http://localhost:8000/borrow" \
  -H "Content-Type: application/json" \
  -d '{
    "member_id": 1,
    "copy_id": 1
  }'
```

### Return a Book
```
bash
curl -X POST "http://localhost:8000/return/1"
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Notes

- Book status `'ว่าง'` means available for borrowing
- Book status `'ถูกยืม'` means the book is currently borrowed
- Due date is automatically set to 7 days from borrow date
- Overdue fine is 10 THB per day
