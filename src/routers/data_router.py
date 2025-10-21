from fastapi import APIRouter, HTTPException
from services import DataService

router = APIRouter(prefix="/data", tags=["data"])

# Initialize service
data_service = DataService()


@router.get("/info")
async def get_data_info():
    """Get dataset information and statistics"""
    try:
        return data_service.get_data_info()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
