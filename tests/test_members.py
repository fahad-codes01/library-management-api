class TestCreateMember:
    """Tests for POST /api/v1/members"""

    def test_create_member(self, client):
        """Should create a new member"""
        response = client.post("/api/v1/members", json={
            "FullName": "John Doe",
            "Address": "456 Main St",
            "Phone": "0899999999",
            "Email": "john@example.com"
        })
        assert response.status_code == 201
        data = response.json()
        assert data["FullName"] == "John Doe"
        assert data["Email"] == "john@example.com"
        assert "MemberID" in data

    def test_create_member_with_register_date(self, client):
        """Should accept RegisterDate if provided"""
        response = client.post("/api/v1/members", json={
            "FullName": "Jane Doe",
            "RegisterDate": "2024-01-15"
        })
        assert response.status_code == 201
        assert response.json()["RegisterDate"] == "2024-01-15"

    def test_create_member_auto_register_date(self, client):
        """Should set RegisterDate to today if not provided"""
        response = client.post("/api/v1/members", json={
            "FullName": "Auto Date User"
        })
        assert response.status_code == 201
        assert response.json()["RegisterDate"] is not None


class TestGetMembers:
    """Tests for GET /api/v1/members"""

    def test_get_members_empty(self, client):
        """Should return empty list when no members exist"""
        response = client.get("/api/v1/members")
        assert response.status_code == 200
        assert response.json() == []

    def test_get_members_with_data(self, client, sample_member):
        """Should return list of members"""
        response = client.get("/api/v1/members")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["FullName"] == "Test User"
