import os
from datetime import datetime
from typing import Dict, Any


def get_health_status(model_path: str) -> Dict[str, Any]:
    """Get detailed health status of the application"""
    model_loaded = os.path.exists(model_path)
    
    return {
        "status": "healthy" if model_loaded else "degraded",
        "timestamp": datetime.now().isoformat(),
        "model_loaded": model_loaded,
        "model_path": model_path,
        "uptime": "N/A"  # Would need to track start time for real uptime
    }
