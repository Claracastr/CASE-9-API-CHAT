from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["mensagem"] == "API de Chat Online"

def test_status():
    response = client.get("/status")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_enviar_mensagem():
    response = client.post(
        "/mensagem",
        json={
            "usuario": "Clara",
            "mensagem": "Olá!"
        }
    )
    assert response.status_code == 200
    assert response.json()["usuario"] == "Clara"
