from pydantic import BaseModel, ConfigDict
from typing import Optional, List


class BookBase(BaseModel):
    BookName: Optional[str] = None
    Publisher: Optional[str] = None
    PublishYear: Optional[int] = None
    CategoryID: Optional[int] = None


class BookResponse(BookBase):
    BookID: int

    model_config = ConfigDict(from_attributes=True)


class BookCopyResponse(BaseModel):
    CopyID: int
    BookID: int
    BookStatus: Optional[str] = None
    ShelfLocation: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class BookDetailResponse(BookBase):
    BookID: int
    copies: List[BookCopyResponse] = []

    model_config = ConfigDict(from_attributes=True)
