"""
Pydantic schemas for request/response validation
"""
from typing import Literal
from pydantic import BaseModel, Field, field_validator


class ForecastRequest(BaseModel):
    """Request schema for demand forecasting endpoint"""
    
    crop_type: str = Field(..., description="Type of crop (e.g., wheat, rice, tomato)")
    region: str = Field(..., description="Region or market identifier")
    historical_monthly_demand: list[float] = Field(
        ..., 
        description="Historical monthly demand values (minimum 3 data points)",
        min_length=3
    )
    seasonal_index: float = Field(
        ..., 
        description="Seasonal adjustment factor (e.g., 1.2 for 20% above normal)",
        ge=0.1,
        le=3.0
    )
    festival_indicator: bool = Field(
        ..., 
        description="Whether a major festival is approaching in next 30 days"
    )
    temperature_avg: float = Field(
        ..., 
        description="Average temperature in Celsius for the region",
        ge=-20.0,
        le=60.0
    )
    
    @field_validator('historical_monthly_demand')
    @classmethod
    def validate_demand_values(cls, v: list[float]) -> list[float]:
        """Ensure all demand values are non-negative"""
        if any(val < 0 for val in v):
            raise ValueError("Demand values must be non-negative")
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "crop_type": "wheat",
                "region": "Punjab",
                "historical_monthly_demand": [1000, 1200, 1150, 1300, 1250, 1400],
                "seasonal_index": 1.15,
                "festival_indicator": True,
                "temperature_avg": 28.5
            }
        }


class ForecastResponse(BaseModel):
    """Response schema for demand forecasting endpoint"""
    
    predicted_next_30_days: float = Field(
        ..., 
        description="Predicted demand for next 30 days",
        ge=0
    )
    weekly_forecast: list[float] = Field(
        ...,
        description="Weekly demand breakdown for 4 weeks",
        min_length=4,
        max_length=4
    )
    demand_trend: Literal["Increasing", "Stable", "Decreasing"] = Field(
        ..., 
        description="Overall trend direction"
    )
    spike_probability: float = Field(
        ..., 
        description="Probability of demand spike (0-1)",
        ge=0.0,
        le=1.0
    )
    confidence_score: float = Field(
        ..., 
        description="Model confidence score (0-1)",
        ge=0.0,
        le=1.0
    )
    risk_level: Literal["Low", "Moderate", "High"] = Field(
        ...,
        description="Business risk level assessment"
    )
    business_recommendation: str = Field(
        ...,
        description="Actionable business recommendation"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "predicted_next_30_days": 1520.5,
                "weekly_forecast": [360.2, 375.8, 385.4, 399.1],
                "demand_trend": "Increasing",
                "spike_probability": 0.72,
                "confidence_score": 0.85,
                "risk_level": "Moderate",
                "business_recommendation": "Increase procurement and storage capacity."
            }
        }
