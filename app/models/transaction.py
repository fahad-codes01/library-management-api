from sqlalchemy import Column, Integer, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base


class BorrowTransaction(Base):
    __tablename__ = "BorrowTransaction"

    TransactionID = Column(Integer, primary_key=True, autoincrement=True)
    MemberID = Column(Integer, ForeignKey("Member.MemberID", onupdate="CASCADE", ondelete="CASCADE"), nullable=True)
    CopyID = Column(Integer, ForeignKey("BookCopy.CopyID", onupdate="CASCADE", ondelete="CASCADE"), nullable=True)
    BorrowDate = Column(Date, nullable=True)
    DueDate = Column(Date, nullable=True)
    ReturnDate = Column(Date, nullable=True)
    Fine = Column(DECIMAL(6, 2), nullable=True)

    # Relationships
    member = relationship("Member", back_populates="borrow_transactions")
    copy = relationship("BookCopy", back_populates="borrow_transactions")
