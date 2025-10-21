from pydantic import BaseModel
from typing import List


class IrisData(BaseModel):
    """Model for single iris prediction input"""
    petal_length: float
    sepal_length: float
    petal_width: float
    sepal_width: float


class IrisResponse(BaseModel):
    """Model for single iris prediction response"""
    response: int


class BatchIrisData(BaseModel):
    """Model for batch iris prediction input"""
    data: List[IrisData]


class BatchIrisResponse(BaseModel):
    """Model for batch iris prediction response"""
    predictions: List[int]


class ModelInfo(BaseModel):
    """Model for model information response"""
    model_type: str
    training_date: str
    accuracy: float
    features: List[str]
    classes: List[str]


class RetrainRequest(BaseModel):
    """Model for model retraining request"""
    max_depth: int = 3
    random_state: int = 12
    test_size: float = 0.3


class HealthDetailed(BaseModel):
    """Model for detailed health check response"""
    status: str
    timestamp: str
    model_loaded: bool
    model_path: str
    uptime: str
