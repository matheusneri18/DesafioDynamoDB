from fastapi import FastAPI

from controller.cliente_controller import (
    router as cliente_router
)

app = FastAPI(
    title="API Clientes",
    version="1.0.0"
)

app.include_router(cliente_router)

