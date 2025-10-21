from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from models import ModelInfo, RetrainRequest
from services import ModelService
from config import Settings

router = APIRouter(prefix="/model", tags=["model"])

# Initialize service
settings = Settings()
model_service = ModelService(settings.model_path)


@router.get("/info", response_model=ModelInfo)
async def get_model_info():
    """Get model information and metadata"""
    try:
        info = model_service.get_model_info()
        return ModelInfo(**info)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Model not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/retrain")
async def retrain_model(retrain_params: RetrainRequest):
    """Retrain the model with new parameters"""
    try:
        result = model_service.retrain_model(retrain_params)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/metrics")
async def get_model_metrics():
    """Get model performance metrics"""
    try:
        return model_service.get_model_metrics()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Model not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/download")
async def download_model():
    """Download the trained model file"""
    try:
        return FileResponse(
            path=settings.model_path,
            filename="iris_model.pkl",
            media_type="application/octet-stream"
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Model not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
