from fastapi import APIRouter
from app.api.v1.endpoints import (
    books,
    members,
    transactions,
)

api_router = APIRouter()
api_router.include_router(books.router)
api_router.include_router(members.router)
api_router.include_router(transactions.router)
