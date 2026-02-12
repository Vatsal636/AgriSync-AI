"""
Core configuration settings for AgriSync AI
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # Application metadata
    APP_NAME: str = "AgriSync AI - Demand Forecasting Engine"
    APP_VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"
    
    # ML model settings
    MODEL_CONFIDENCE_THRESHOLD: float = 0.7
    SPIKE_PROBABILITY_THRESHOLD: float = 0.6
    
    # Forecasting parameters
    FORECAST_HORIZON_DAYS: int = 30
    MIN_HISTORICAL_DATA_POINTS: int = 3
    
    class Config:
        case_sensitive = True


# Global settings instance
settings = Settings()
