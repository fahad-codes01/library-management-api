from datetime import date, timedelta
from decimal import Decimal

from app.models import BorrowTransaction


class TestBorrowBook:
    """Tests for POST /api/v1/transactions/borrow"""

    def test_borrow_book_success(self, client, sample_member, sample_book_with_copy):
        """Should successfully borrow an available book"""
        book, copy = sample_book_with_copy
        response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        assert response.status_code == 201
        data = response.json()
        assert data["MemberID"] == sample_member.MemberID
        assert data["CopyID"] == copy.CopyID
        assert data["BorrowDate"] == str(date.today())
        assert data["DueDate"] == str(date.today() + timedelta(days=7))

    def test_borrow_updates_book_status(self, client, db_session, sample_member, sample_book_with_copy):
        """Should update BookCopy status to 'ถูกยืม' after borrowing"""
        book, copy = sample_book_with_copy
        client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        db_session.refresh(copy)
        assert copy.BookStatus == "ถูกยืม"

    def test_borrow_unavailable_book(self, client, db_session, sample_member, sample_book_with_copy):
        """Should return 400 when book is already borrowed"""
        book, copy = sample_book_with_copy

        # First borrow — should succeed
        client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })

        # Second borrow — should fail
        response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        assert response.status_code == 400
        assert "not available" in response.json()["detail"]

    def test_borrow_nonexistent_member(self, client, sample_book_with_copy):
        """Should return 404 for nonexistent member"""
        book, copy = sample_book_with_copy
        response = client.post("/api/v1/transactions/borrow", json={
            "member_id": 999,
            "copy_id": copy.CopyID
        })
        assert response.status_code == 404
        assert "Member not found" in response.json()["detail"]

    def test_borrow_nonexistent_copy(self, client, sample_member):
        """Should return 404 for nonexistent book copy"""
        response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": 999
        })
        assert response.status_code == 404
        assert "Book copy not found" in response.json()["detail"]


class TestReturnBook:
    """Tests for POST /api/v1/transactions/return/{transaction_id}"""

    def test_return_book_on_time(self, client, sample_member, sample_book_with_copy):
        """Should return book with no fine when on time"""
        book, copy = sample_book_with_copy

        # Borrow first
        borrow_response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        transaction_id = borrow_response.json()["TransactionID"]

        # Return
        response = client.post(f"/api/v1/transactions/return/{transaction_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["ReturnDate"] == str(date.today())
        assert float(data["Fine"]) == 0.0
        assert data["message"] == "Book returned successfully"

    def test_return_updates_book_status(self, client, db_session, sample_member, sample_book_with_copy):
        """Should update BookCopy status back to 'ว่าง' after return"""
        book, copy = sample_book_with_copy

        borrow_response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        transaction_id = borrow_response.json()["TransactionID"]

        client.post(f"/api/v1/transactions/return/{transaction_id}")
        db_session.refresh(copy)
        assert copy.BookStatus == "ว่าง"

    def test_return_overdue_with_fine(self, client, db_session, sample_member, sample_book_with_copy):
        """Should calculate fine for overdue books (10 THB/day)"""
        book, copy = sample_book_with_copy
        days_overdue = 3

        # Create a transaction manually with past dates to simulate overdue
        transaction = BorrowTransaction(
            MemberID=sample_member.MemberID,
            CopyID=copy.CopyID,
            BorrowDate=date.today() - timedelta(days=10),
            DueDate=date.today() - timedelta(days=days_overdue),
            ReturnDate=None,
            Fine=Decimal("0.00")
        )
        copy.BookStatus = "ถูกยืม"
        db_session.add(transaction)
        db_session.commit()
        db_session.refresh(transaction)

        response = client.post(f"/api/v1/transactions/return/{transaction.TransactionID}")
        assert response.status_code == 200
        data = response.json()
        expected_fine = float(days_overdue * 10)
        assert float(data["Fine"]) == expected_fine
        assert "Overdue fine" in data["message"]

    def test_return_already_returned(self, client, sample_member, sample_book_with_copy):
        """Should return 400 when book is already returned"""
        book, copy = sample_book_with_copy

        borrow_response = client.post("/api/v1/transactions/borrow", json={
            "member_id": sample_member.MemberID,
            "copy_id": copy.CopyID
        })
        transaction_id = borrow_response.json()["TransactionID"]

        # Return first time — ok
        client.post(f"/api/v1/transactions/return/{transaction_id}")

        # Return second time — should fail
        response = client.post(f"/api/v1/transactions/return/{transaction_id}")
        assert response.status_code == 400
        assert "already been returned" in response.json()["detail"]

    def test_return_nonexistent_transaction(self, client):
        """Should return 404 for nonexistent transaction"""
        response = client.post("/api/v1/transactions/return/999")
        assert response.status_code == 404
        assert "Transaction not found" in response.json()["detail"]
