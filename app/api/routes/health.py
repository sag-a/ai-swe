from fastapi import APIRouter

router = APIRouter(tags=["health check"])

@router.get("/health")
async def get_health():
    return {"status":"ok"}