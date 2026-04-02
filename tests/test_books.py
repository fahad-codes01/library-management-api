class TestGetBooks:
    """Tests for GET /api/v1/books"""

    def test_get_books_empty(self, client):
        """Should return empty list when no books exist"""
        response = client.get("/api/v1/books")
        assert response.status_code == 200
        assert response.json() == []

    def test_get_books_with_data(self, client, sample_book_with_copy):
        """Should return list of books"""
        response = client.get("/api/v1/books")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["BookName"] == "Test Book"

    def test_get_books_pagination(self, client, sample_book_with_copy):
        """Should support skip and limit parameters"""
        response = client.get("/api/v1/books?skip=0&limit=1")
        assert response.status_code == 200
        assert len(response.json()) <= 1


class TestGetBookDetail:
    """Tests for GET /api/v1/books/{book_id}"""

    def test_get_book_detail(self, client, sample_book_with_copy):
        """Should return book with copies"""
        book, copy = sample_book_with_copy
        response = client.get(f"/api/v1/books/{book.BookID}")
        assert response.status_code == 200
        data = response.json()
        assert data["BookName"] == "Test Book"
        assert len(data["copies"]) == 1
        assert data["copies"][0]["BookStatus"] == "ว่าง"

    def test_get_book_not_found(self, client):
        """Should return 404 for nonexistent book"""
        response = client.get("/api/v1/books/999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Book not found"
