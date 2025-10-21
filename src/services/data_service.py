from typing import Dict, Any
from utils import get_data_info


class DataService:
    """Service for handling data operations"""
    
    def get_data_info(self) -> Dict[str, Any]:
        """Get dataset information"""
        return get_data_info()
