from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Test 1 — Root endpoint
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "world"}  # matches your main.py
    print("✅ test_root passed")

# Test 2 — Item endpoint without query param
def test_read_item():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json() == {"item_id": 1, "q": None}  # q is None by default
    print("✅ test_read_item passed")

# Test 3 — Item endpoint with query param
def test_read_item_with_query():
    response = client.get("/items/1?q=hello")
    assert response.status_code == 200
    assert response.json() == {"item_id": 1, "q": "hello"}
    print("✅ test_read_item_with_query passed")
