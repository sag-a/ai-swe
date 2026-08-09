from fastapi import FastAPI

from app.api.routes import health, upload


def create_app()-> FastAPI:
    app = FastAPI()
    app.include_router(health.router)
    app.include_router(upload.router)
    return app

app = create_app()



