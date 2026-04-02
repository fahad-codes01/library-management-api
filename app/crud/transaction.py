from sqlalchemy.orm import Session
from app.models.transaction import BorrowTransaction
from app.crud.book import get_book_copy
from datetime import date, timedelta
from decimal import Decimal
from typing import Optional


def create_borrow_transaction(
    db: Session,
    member_id: int,
    copy_id: int
) -> BorrowTransaction:
    """Create a new borrow transaction"""
    today = date.today()
    due_date = today + timedelta(days=7)

    # Update book copy status BEFORE creating transaction (atomic commit)
    book_copy = get_book_copy(db, copy_id)
    if book_copy:
        book_copy.BookStatus = 'ถูกยืม'

    transaction = BorrowTransaction(
        MemberID=member_id,
        CopyID=copy_id,
        BorrowDate=today,
        DueDate=due_date,
        ReturnDate=None,
        Fine=Decimal("0.00")
    )
    db.add(transaction)

    # Single commit — both status update and transaction creation
    db.commit()
    db.refresh(transaction)

    return transaction


def get_transaction(db: Session, transaction_id: int) -> Optional[BorrowTransaction]:
    """Get transaction by ID"""
    return db.query(BorrowTransaction).filter(
        BorrowTransaction.TransactionID == transaction_id
    ).first()


def return_book(db: Session, transaction_id: int) -> BorrowTransaction:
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
