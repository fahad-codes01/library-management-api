from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional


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

    model_config = ConfigDict(from_attributes=True)
