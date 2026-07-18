from fastapi import APIRouter

from .service import health_service
from .schema import HealthResponse

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get(
    "",
    response_model=HealthResponse
)
def health():

    return health_service.check()