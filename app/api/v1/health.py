from fastapi import APIRouter

from app.schemas.response import HealthResponse

router = APIRouter()

@router.get(
        "/health",
        response_model=HealthResponse
)

def health_check():

    return HealthResponse(
        status="ok",
        message="API funcionando corretamente"
    )