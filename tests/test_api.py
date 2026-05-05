from fastapi.testclient import TestClient
from virtual_plc.hmi.app import app

client = TestClient(app)

def test_get_state():
    response = client.get("/api/state")
    assert response.status_code == 200
    data = response.json()
    assert "coils" in data
    assert "registers" in data

def test_write_coil():
    response = client.post("/api/coil/3/1")
    assert response.status_code == 200

def test_write_register():
    response = client.post("/api/register/2/55")
    assert response.status_code == 200
