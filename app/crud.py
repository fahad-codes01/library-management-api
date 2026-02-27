from sqlalchemy.orm import Session
from app import models, schemas
from datetime import date, timedelta
from decimal import Decimal
from typing import List, Optional


# ============ Member CRUD ============
def create_member(db: Session, member: schemas.MemberCreate) -> models.Member:
    """Create a new member"""
    db_member = models.Member(**member.model_dump())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member


def get_members(db: Session, skip: int = 0, limit: int = 100) -> List[models.Member]:
    """Get all members"""
    return db.query(models.Member).offset(skip).limit(limit).all()


def get_member(db: Session, member_id: int) -> Optional[models.Member]:
    """Get member by ID"""
    return db.query(models.Member).filter(models.Member.MemberID == member_id).first()


# ============ Book CRUD ============
def get_books(db: Session, skip: int = 0, limit: int = 100) -> List[models.Book]:
    """Get all books"""
    return db.query(models.Book).offset(skip).limit(limit).all()


def get_book(db: Session, book_id: int) -> Optional[models.Book]:
    """Get book by ID"""
    return db.query(models.Book).filter(models.Book.BookID == book_id).first()


def get_book_copy(db: Session, copy_id: int) -> Optional[models.BookCopy]:
    """Get book copy by ID"""
    return db.query(models.BookCopy).filter(models.BookCopy.CopyID == copy_id).first()


# ============ Borrow Transaction CRUD ============
def create_borrow_transaction(
    db: Session,
    member_id: int,
    copy_id: int
) -> models.BorrowTransaction:
    """Create a new borrow transaction"""
    today = date.today()
    due_date = today + timedelta(days=7)

    transaction = models.BorrowTransaction(
        MemberID=member_id,
        CopyID=copy_id,
        BorrowDate=today,
        DueDate=due_date,
        ReturnDate=None,
        Fine=Decimal("0.00")
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_transaction(db: Session, transaction_id: int) -> Optional[models.BorrowTransaction]:
    """Get transaction by ID"""
    return db.query(models.BorrowTransaction).filter(
        models.BorrowTransaction.TransactionID == transaction_id
    ).first()


def return_book(db: Session, transaction_id: int) -> models.BorrowTransaction:
    """Process book return"""
    transaction = get_transaction(db, transaction_id)
    if not transaction:
        return None

    today = date.today()
    transaction.ReturnDate = today

    # Calculate fine if overdue
    if today > transaction.DueDate:
        days_overdue = (today - transaction.DueDate).days
        fine_per_day = Decimal("10.00")
        transaction.Fine = days_overdue * fine_per_day

    # Update book copy status to 'ว่าง' (available)
    if transaction.CopyID:
        book_copy = get_book_copy(db, transaction.CopyID)
        if book_copy:
            book_copy.BookStatus = 'ว่าง'

    db.commit()
    db.refresh(transaction)
    return transaction
