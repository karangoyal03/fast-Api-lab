from fastapi import FastAPI
from config import Settings
from routers import prediction_router, model_router, data_router, health_router

# Initialize settings
settings = Settings()

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A comprehensive ML API for Iris classification with model management capabilities"
)

# Include routers
app.include_router(health_router)
app.include_router(prediction_router)
app.include_router(model_router)
app.include_router(data_router)


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Iris ML API",
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/health"
    }