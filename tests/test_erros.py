from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_usuario_vazio():

    response = client.post(
        "/mensagem",
        json={
            "usuario": "",
            "mensagem": "teste"
        }
    )

    assert response.status_code == 422


def test_mensagem_vazia():

    response = client.post(
        "/mensagem",
        json={
            "usuario": "Clara",
            "mensagem": ""
        }
    )

    assert response.status_code == 422