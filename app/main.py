from fastapi import FastAPI

from app.routes import router
from app.websocket import router_ws

from app.database import engine

from app.models_db import Base


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Chat API",
    version="1.0"
)

app.include_router(router)

app.include_router(router_ws)