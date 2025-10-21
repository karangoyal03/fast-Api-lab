from typing import Dict, Any
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
from data import load_data, split_data
from utils import load_model, save_model, get_model_info
from models import RetrainRequest


class ModelService:
    """Service for handling model operations"""
    
    def __init__(self, model_path: str):
        self.model_path = model_path
        self.model_metrics: Dict[str, Any] = {}
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get model information"""
        return get_model_info(self.model_path, self.model_metrics)
    
    def get_model_metrics(self) -> Dict[str, Any]:
        """Get model performance metrics"""
        if not self.model_metrics:
            self._calculate_metrics()
        return self.model_metrics
    
    def retrain_model(self, retrain_params: RetrainRequest) -> Dict[str, Any]:
        """Retrain the model with new parameters"""
        # Load and split data
        X, y = load_data()
        X_train, X_test, y_train, y_test = split_data(X, y)
        
        # Train new model with custom parameters
        dt_classifier = DecisionTreeClassifier(
            max_depth=retrain_params.max_depth, 
            random_state=retrain_params.random_state
        )
        dt_classifier.fit(X_train, y_train)
        
        # Save model
        save_model(dt_classifier, self.model_path)
        
        # Calculate and store metrics
        y_pred = dt_classifier.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        self.model_metrics['accuracy'] = accuracy
        self.model_metrics['classification_report'] = classification_report(y_test, y_pred, output_dict=True)
        
        return {
            "message": "Model retrained successfully",
            "accuracy": accuracy,
            "parameters": retrain_params.dict()
        }
    
    def _calculate_metrics(self):
        """Calculate model metrics if not available"""
        model = load_model(self.model_path)
        X, y = load_data()
        _, X_test, _, y_test = split_data(X, y)
        y_pred = model.predict(X_test)
        
        self.model_metrics['accuracy'] = accuracy_score(y_test, y_pred)
        self.model_metrics['classification_report'] = classification_report(y_test, y_pred, output_dict=True)
