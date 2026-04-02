from sqlalchemy.orm import Session
from app.models.book import Book, BookCopy
from typing import List, Optional


def get_books(db: Session, skip: int = 0, limit: int = 100) -> List[Book]:
    """Get all books"""
    return db.query(Book).offset(skip).limit(limit).all()


def get_book(db: Session, book_id: int) -> Optional[Book]:
    """Get book by ID"""
    return db.query(Book).filter(Book.BookID == book_id).first()


def get_book_copy(db: Session, copy_id: int) -> Optional[BookCopy]:
    """Get book copy by ID"""
    return db.query(BookCopy).filter(BookCopy.CopyID == copy_id).first()
