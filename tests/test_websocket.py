from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_websocket():

    with client.websocket_connect("/ws") as ws:

        ws.send_text("Oi")

        resposta = ws.receive_text()

        assert resposta == "Recebido: Oi"