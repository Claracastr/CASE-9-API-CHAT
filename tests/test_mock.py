from unittest.mock import patch

from app.moderation import verificar_mensagem


@patch("app.moderation.requests.get")
def test_mock_api(mock_get):

    mock_get.return_value.status_code = 200

    resultado = verificar_mensagem()

    assert resultado == 200