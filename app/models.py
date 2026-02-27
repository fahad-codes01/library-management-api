from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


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


class Category(Base):
    __tablename__ = "Category"

    CategoryID = Column(Integer, primary_key=True, autoincrement=True)
    CategoryName = Column(String(50), nullable=True)

    # Relationships
    books = relationship("Book", back_populates="category")


class Book(Base):
    __tablename__ = "Book"

    BookID = Column(Integer, primary_key=True, autoincrement=True)
    BookName = Column(String(100), nullable=True)
    Publisher = Column(String(100), nullable=True)
    PublishYear = Column(Integer, nullable=True)  # YEAR in MySQL maps to Integer
    CategoryID = Column(Integer, ForeignKey("Category.CategoryID", onupdate="CASCADE", ondelete="SET NULL"), nullable=True)

    # Relationships
    category = relationship("Category", back_populates="books")
    book_authors = relationship("BookAuthor", back_populates="book")
    copies = relationship("BookCopy", back_populates="book")


class Author(Base):
    __tablename__ = "Author"

    AuthorID = Column(Integer, primary_key=True, autoincrement=True)
    AuthorName = Column(String(100), nullable=True)

    # Relationships
    book_authors = relationship("BookAuthor", back_populates="author")


class BookAuthor(Base):
    __tablename__ = "BookAuthor"

    BookAuthorID = Column(Integer, primary_key=True, autoincrement=True)
    BookID = Column(Integer, ForeignKey("Book.BookID", onupdate="CASCADE", ondelete="CASCADE"), nullable=True)
    AuthorID = Column(Integer, ForeignKey("Author.AuthorID", onupdate="CASCADE", ondelete="CASCADE"), nullable=True)

    # Relationships
    book = relationship("Book", back_populates="book_authors")
    author = relationship("Author", back_populates="book_authors")


class BookCopy(Base):
    __tablename__ = "BookCopy"

    CopyID = Column(Integer, primary_key=True, autoincrement=True)
    BookID = Column(Integer, ForeignKey("Book.BookID", onupdate="CASCADE", ondelete="CASCADE"), nullable=True)
    BookStatus = Column(String(20), nullable=True)
    ShelfLocation = Column(String(50), nullable=True)

    # Relationships
    book = relationship("Book", back_populates="copies")
    borrow_transactions = relationship("BorrowTransaction", back_populates="copy")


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
