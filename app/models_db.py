from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String

class Base(DeclarativeBase):
    pass

class Mensagem(Base):

    __tablename__ = "mensagens"

    id = Column(Integer, primary_key=True)
    usuario = Column(String)
    mensagem = Column(String)