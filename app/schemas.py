from pydantic import BaseModel
from datetime import date
from decimal import Decimal
from typing import Optional, List


# ============ Member Schemas ============
class MemberBase(BaseModel):
    FullName: Optional[str] = None
    Address: Optional[str] = None
    Phone: Optional[str] = None
    Email: Optional[str] = None
    RegisterDate: Optional[date] = None


class MemberCreate(MemberBase):
    pass


class MemberResponse(MemberBase):
    MemberID: int

    class Config:
        from_attributes = True


# ============ Book Schemas ============
class BookBase(BaseModel):
    BookName: Optional[str] = None
    Publisher: Optional[str] = None
    PublishYear: Optional[int] = None
    CategoryID: Optional[int] = None


class BookResponse(BookBase):
    BookID: int

    class Config:
        from_attributes = True


class BookCopyResponse(BaseModel):
    CopyID: int
    BookID: int
    BookStatus: Optional[str] = None
    ShelfLocation: Optional[str] = None

    class Config:
        from_attributes = True


class BookDetailResponse(BookBase):
    BookID: int
    copies: List[BookCopyResponse] = []

    class Config:
        from_attributes = True


# ============ Borrow Transaction Schemas ============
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

    class Config:
        from_attributes = True


class ReturnResponse(BaseModel):
    TransactionID: int
    MemberID: int
    CopyID: int
    BorrowDate: date
    DueDate: date
    ReturnDate: date
    Fine: Decimal
    message: str


# ============ Error Response ============
class ErrorResponse(BaseModel):
    detail: str
