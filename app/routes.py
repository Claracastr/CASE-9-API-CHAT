from fastapi import APIRouter
from app.models import Message

router = APIRouter()

@router.get("/")
def home():
    return {"mensagem": "API de Chat Online"}

@router.get("/status")
def status():
    return {"status": "online"}

@router.post("/mensagem")
def enviar_mensagem(msg: Message):
    return {
        "usuario": msg.usuario,
        "mensagem": msg.mensagem
    }
