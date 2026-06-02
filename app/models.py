from pydantic import BaseModel

class Message(BaseModel):
    usuario: str
    mensagem: str
