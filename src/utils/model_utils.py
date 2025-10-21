import joblib
import os
from datetime import datetime
from typing import Dict, Any, Optional
from sklearn.tree import DecisionTreeClassifier


def load_model(model_path: str):
    """Load a trained model from file"""
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")
    return joblib.load(model_path)


def save_model(model, model_path: str):
    """Save a trained model to file"""
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(model, model_path)


def get_model_info(model_path: str, model_metrics: Dict[str, Any]) -> Dict[str, Any]:
    """Get model information and metadata"""
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")
    
    model = load_model(model_path)
    accuracy = model_metrics.get('accuracy', 0.0)
    
    return {
        "model_type": type(model).__name__,
        "training_date": datetime.fromtimestamp(os.path.getmtime(model_path)).isoformat(),
        "accuracy": accuracy,
        "features": ["sepal_length", "sepal_width", "petal_length", "petal_width"],
        "classes": ["setosa", "versicolor", "virginica"]
    }
