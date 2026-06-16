from fastapi import APIRouter
from fastapi import HTTPException

from app.models import Message
from app.database import SessionLocal

from app.models_db import Mensagem

from app.moderation import verificar_mensagem


router = APIRouter()


@router.get("/")
def home():

    return {
        "mensagem": "API de Chat Online"
    }


@router.get("/status")
def status():

    return {
        "status": "online"
    }


@router.post("/mensagem", status_code=201)
def enviar_mensagem(msg: Message):

    db = SessionLocal()

    try:

        status = verificar_mensagem()

        if status != 200:

            raise HTTPException(
                status_code=503,
                detail="Serviço externo indisponível"
            )

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Erro ao acessar API externa"
        )

    nova_mensagem = Mensagem(
        usuario=msg.usuario,
        mensagem=msg.mensagem
    )

    db.add(nova_mensagem)

    db.commit()

    return {
        "usuario": msg.usuario,
        "mensagem": msg.mensagem
    }


@router.get("/mensagens")
def listar_mensagens():

    db = SessionLocal()

    mensagens = db.query(Mensagem).all()

    return [
        {
            "id": m.id,
            "usuario": m.usuario,
            "mensagem": m.mensagem
        }
        for m in mensagens
    ]