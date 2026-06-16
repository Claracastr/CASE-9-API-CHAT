from pydantic import BaseModel, Field

class Message(BaseModel):

    usuario: str = Field(min_length=1)

    mensagem: str = Field(min_length=1)