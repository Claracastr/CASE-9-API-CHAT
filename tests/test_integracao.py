from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_fluxo_salvar_e_listar():

    envio = client.post(
        "/mensagem",
        json={
            "usuario": "Clara",
            "mensagem": "Teste integração"
        }
    )

    assert envio.status_code == 201

    consulta = client.get("/mensagens")

    assert consulta.status_code == 200

    assert len(consulta.json()) > 0