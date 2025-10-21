from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings and configuration"""
    
    # Model settings
    model_path: str = "../model/iris_model.pkl"
    model_type: str = "DecisionTreeClassifier"
    
    # Training settings
    default_max_depth: int = 3
    default_random_state: int = 12
    default_test_size: float = 0.3
    
    # API settings
    app_name: str = "Iris ML API"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # Prediction history settings
    max_history_size: int = 1000
    
    class Config:
        env_file = ".env"
        case_sensitive = False
