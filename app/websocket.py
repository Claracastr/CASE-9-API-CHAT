from fastapi import APIRouter
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

router_ws = APIRouter()


@router_ws.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    try:

        while True:

            mensagem = await websocket.receive_text()

            await websocket.send_text(
                f"Recebido: {mensagem}"
            )

    except WebSocketDisconnect:

        print("Cliente desconectado")