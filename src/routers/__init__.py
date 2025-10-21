from .prediction_router import router as prediction_router
from .model_router import router as model_router
from .data_router import router as data_router
from .health_router import router as health_router

__all__ = [
    "prediction_router",
    "model_router",
    "data_router", 
    "health_router"
]
