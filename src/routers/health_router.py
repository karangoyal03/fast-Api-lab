from fastapi import APIRouter, status
from models import HealthDetailed
from utils import get_health_status
from config import Settings

router = APIRouter(prefix="/health", tags=["health"])

# Initialize settings
settings = Settings()


@router.get("/", status_code=status.HTTP_200_OK)
async def health_ping():
    """Basic health check"""
    return {"status": "healthy"}


@router.get("/detailed", response_model=HealthDetailed)
async def health_detailed():
    """Detailed health check with system status"""
    try:
        health_data = get_health_status(settings.model_path)
        return HealthDetailed(**health_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
