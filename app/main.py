from fastapi import FastAPI

from app.api.routes import health


def create_app()-> FastAPI:
    app = FastAPI()
    app.include_router(health.router)
    return app

app = create_app()

# when a client hits /, our server sends back hello world
# we program the server so that for GET requests to /, it returns hello world
# we have have many requests to one path, like GET to /, POST to /, DELETE to /, etc.
# tldr: we program what the server returns when a path is hit and with what request. mapping (method, path) → a function.
@app.get("/")
async def root():
    return {"message": "Hello world!"}


