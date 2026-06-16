from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_fluxo_completo():

    envio = client.post(
        "/mensagem",
        json={
            "usuario": "Clara",
            "mensagem": "Fluxo E2E"
        }
    )

    assert envio.status_code == 201

    consulta = client.get("/mensagens")

    assert consulta.status_code == 200

    mensagens = consulta.json()

    assert any(
        m["mensagem"] == "Fluxo E2E"
        for m in mensagens
    )
    