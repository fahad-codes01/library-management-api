from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import relationship
from app.db.base_class import Base


class Member(Base):
    __tablename__ = "Member"

    MemberID = Column(Integer, primary_key=True, autoincrement=True)
    FullName = Column(String(100), nullable=True)
    Address = Column(String(255), nullable=True)
    Phone = Column(String(15), nullable=True)
    Email = Column(String(100), nullable=True)
    RegisterDate = Column(Date, nullable=True)

    # Relationships
    borrow_transactions = relationship("BorrowTransaction", back_populates="member")
