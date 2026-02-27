from fastapi import FastAPI
from app.routers import books, members, transactions
from app.database import engine, Base

# Initialize FastAPI app
app = FastAPI(
    title="Library Management System",
    description="A REST API for managing library books, members, and borrow transactions",
    version="1.0.0"
)

# Register routers
app.include_router(books.router)
app.include_router(members.router)
app.include_router(transactions.router)


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Library Management System API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
