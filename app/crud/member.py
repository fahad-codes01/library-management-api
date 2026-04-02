from sqlalchemy.orm import Session
from app.models.member import Member
from app.schemas.member import MemberCreate
from typing import List, Optional


def create_member(db: Session, member: MemberCreate) -> Member:
    """Create a new member"""
    db_member = Member(**member.model_dump())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member


def get_members(db: Session, skip: int = 0, limit: int = 100) -> List[Member]:
    """Get all members"""
    return db.query(Member).offset(skip).limit(limit).all()


def get_member(db: Session, member_id: int) -> Optional[Member]:
    """Get member by ID"""
    return db.query(Member).filter(Member.MemberID == member_id).first()
