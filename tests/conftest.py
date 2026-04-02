import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base_class import Base
from app.db.session import get_db
from app.main import app

# Import all models so they are registered with Base.metadata
from app.models import Member, Category, Book, Author, BookAuthor, BookCopy, BorrowTransaction  # noqa: F401

# SQLite in-memory database for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test"""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Create a test client with overridden DB dependency"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def sample_member(db_session):
    """Create a sample member for testing"""
    from datetime import date
    member = Member(
        FullName="Test User",
        Address="123 Test St",
        Phone="0812345678",
        Email="test@example.com",
        RegisterDate=date.today()
    )
    db_session.add(member)
    db_session.commit()
    db_session.refresh(member)
    return member


@pytest.fixture
def sample_book_with_copy(db_session):
    """Create a sample book with an available copy for testing"""
    category = Category(CategoryName="Fiction")
    db_session.add(category)
    db_session.commit()
    db_session.refresh(category)

    book = Book(
        BookName="Test Book",
        Publisher="Test Publisher",
        PublishYear=2024,
        CategoryID=category.CategoryID
    )
    db_session.add(book)
    db_session.commit()
    db_session.refresh(book)

    copy = BookCopy(
        BookID=book.BookID,
        BookStatus="ว่าง",
        ShelfLocation="A-01"
    )
    db_session.add(copy)
    db_session.commit()
    db_session.refresh(copy)

    return book, copy
