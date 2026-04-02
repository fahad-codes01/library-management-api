from pydantic import BaseModel, ConfigDict
from datetime import date
from decimal import Decimal
from typing import Optional


class BorrowTransactionBase(BaseModel):
    MemberID: Optional[int] = None
    CopyID: Optional[int] = None
    BorrowDate: Optional[date] = None
    DueDate: Optional[date] = None
    ReturnDate: Optional[date] = None
    Fine: Optional[Decimal] = None


class BorrowCreate(BaseModel):
    member_id: int
    copy_id: int


class BorrowResponse(BorrowTransactionBase):
    TransactionID: int

    model_config = ConfigDict(from_attributes=True)


class ReturnResponse(BaseModel):
    TransactionID: int
    MemberID: int
    CopyID: int
    BorrowDate: date
    DueDate: date
    ReturnDate: date
    Fine: Decimal
    message: str


class ErrorResponse(BaseModel):
    detail: str
