from fastapi import FastAPI

from app.api.routes import dataset, health, upload


def create_app()-> FastAPI:
    app = FastAPI()
    app.include_router(health.router)
    app.include_router(upload.router)
    app.include_router(dataset.router)
    return app

app = create_app()



