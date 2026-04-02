from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app.db.session import get_db
from app import crud, schemas

router = APIRouter(prefix="/members", tags=["members"])


@router.post("", response_model=schemas.MemberResponse, status_code=status.HTTP_201_CREATED)
def create_member(member: schemas.MemberCreate, db: Session = Depends(get_db)):
    """Create a new member"""
    # Set register date to today if not provided
    member_data = member.model_dump()
    if not member_data.get("RegisterDate"):
        member_data["RegisterDate"] = date.today()
    
    db_member = crud.create_member(db, schemas.MemberCreate(**member_data))
    return db_member


@router.get("", response_model=List[schemas.MemberResponse])
def get_members(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all members"""
    members = crud.get_members(db, skip=skip, limit=limit)
    return members
