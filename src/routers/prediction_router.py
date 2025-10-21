from fastapi import APIRouter, HTTPException, Query
from models import IrisData, IrisResponse, BatchIrisData, BatchIrisResponse
from services import PredictionService

router = APIRouter(prefix="/predict", tags=["predictions"])

# Initialize service
prediction_service = PredictionService()


@router.post("/", response_model=IrisResponse)
async def predict_iris(iris_features: IrisData):
    """Make a single iris prediction"""
    try:
        prediction = prediction_service.predict_single(iris_features)
        return IrisResponse(response=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch", response_model=BatchIrisResponse)
async def predict_iris_batch(batch_data: BatchIrisData):
    """Make batch iris predictions"""
    try:
        predictions = prediction_service.predict_batch(batch_data.data)
        return BatchIrisResponse(predictions=predictions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
async def get_prediction_history(limit: int = Query(100, ge=1, le=1000)):
    """Get prediction history"""
    try:
        return prediction_service.get_prediction_history(limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
