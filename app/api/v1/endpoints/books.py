from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app import crud, schemas

router = APIRouter(prefix="/books", tags=["books"])


@router.get("", response_model=List[schemas.BookResponse])
def get_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all books"""
    books = crud.get_books(db, skip=skip, limit=limit)
    return books


@router.get("/{book_id}", response_model=schemas.BookDetailResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    """Get a book by ID with its copies"""
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return book
