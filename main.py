from contextlib import asynccontextmanager
from fastapi import FastAPI

from config.database import Base, engine

from controlers.auth_controller import (
    router as auth_router
)

from controlers.task_controller import (
    router as task_router
)

# IMPORTAR MODELOS
from models.user_model import User
from models.task_model import Task


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(
        bind=engine
    )

    yield


app = FastAPI(
    title="My Tasks Project",
    version="0.1",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(task_router)


@app.get("/")
async def welcome():
    return {
        "mensaje": "¡Bienvenido a API!"
    }