from typing import List, Dict, Any
from datetime import datetime
from predict import predict_data
from models import IrisData


class PredictionService:
    """Service for handling prediction operations"""
    
    def __init__(self):
        self.prediction_history: List[Dict[str, Any]] = []
    
    def predict_single(self, iris_data: IrisData) -> int:
        """Make a single prediction"""
        features = [[iris_data.sepal_length, iris_data.sepal_width,
                    iris_data.petal_length, iris_data.petal_width]]
        
        prediction = predict_data(features)
        prediction_value = int(prediction[0])
        
        # Store in history
        self._store_prediction(iris_data, prediction_value)
        
        return prediction_value
    
    def predict_batch(self, batch_data: List[IrisData]) -> List[int]:
        """Make batch predictions"""
        features = []
        for iris_data in batch_data:
            features.append([iris_data.sepal_length, iris_data.sepal_width,
                           iris_data.petal_length, iris_data.petal_width])
        
        predictions = predict_data(features)
        prediction_values = [int(p) for p in predictions]
        
        # Store in history
        for i, prediction in enumerate(prediction_values):
            self._store_prediction(batch_data[i], prediction)
        
        return prediction_values
    
    def get_prediction_history(self, limit: int = 100) -> Dict[str, Any]:
        """Get prediction history"""
        return {
            "total_predictions": len(self.prediction_history),
            "recent_predictions": self.prediction_history[-limit:] if self.prediction_history else []
        }
    
    def _store_prediction(self, iris_data: IrisData, prediction: int):
        """Store prediction in history"""
        self.prediction_history.append({
            "timestamp": datetime.now().isoformat(),
            "input": iris_data.dict(),
            "prediction": prediction
        })
