from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="", tags=["transactions"])


@router.post("/borrow", response_model=schemas.BorrowResponse, status_code=status.HTTP_201_CREATED)
def borrow_book(borrow_data: schemas.BorrowCreate, db: Session = Depends(get_db)):
    """Borrow a book copy"""
    # Check if member exists
    member = crud.get_member(db, borrow_data.member_id)
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member not found"
        )

    # Check if book copy exists
    book_copy = crud.get_book_copy(db, borrow_data.copy_id)
    if not book_copy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book copy not found"
        )

    # Check if book is available (BookStatus == 'ว่าง')
    if book_copy.BookStatus != 'ว่าง':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book copy is not available for borrowing"
        )

    # Update book copy status to 'ถูกยืม' (borrowed)
    book_copy.BookStatus = 'ถูกยืม'
    db.commit()

    # Create borrow transaction
    transaction = crud.create_borrow_transaction(
        db,
        member_id=borrow_data.member_id,
        copy_id=borrow_data.copy_id
    )

    return transaction


@router.post("/return/{transaction_id}", response_model=schemas.ReturnResponse)
def return_book(transaction_id: int, db: Session = Depends(get_db)):
    """Return a borrowed book"""
    # Get the transaction
    transaction = crud.get_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )

    # Check if already returned
    if transaction.ReturnDate is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book has already been returned"
        )

    # Process return - updates ReturnDate and Fine (if overdue), sets BookStatus to 'ว่าง'
    updated_transaction = crud.return_book(db, transaction_id)

    # Build response message based on fine amount
    message = "Book returned successfully"
    if updated_transaction.Fine and updated_transaction.Fine > 0:
        message = f"Book returned successfully. Overdue fine: {updated_transaction.Fine} THB"

    return schemas.ReturnResponse(
        TransactionID=updated_transaction.TransactionID,
        MemberID=updated_transaction.MemberID,
        CopyID=updated_transaction.CopyID,
        BorrowDate=updated_transaction.BorrowDate,
        DueDate=updated_transaction.DueDate,
        ReturnDate=updated_transaction.ReturnDate,
        Fine=updated_transaction.Fine,
        message=message
    )
