"""
Forecasting Service - Business Logic Layer

This service orchestrates the forecasting workflow:
1. Validate input data
2. Call ML model
3. Transform results
4. Apply business rules

Keeps business logic separate from API routing and ML implementation.
"""
from app.schemas.forecast import ForecastRequest, ForecastResponse
from app.ml.forecast_model import get_model
from app.core.config import settings


class ForecastService:
    """Service for handling demand forecasting business logic"""
    
    def __init__(self):
        self.model = get_model()
    
    def _assess_risk_level(
        self,
        spike_probability: float,
        confidence_score: float,
        demand_trend: str
    ) -> str:
        """
        Assess business risk level based on prediction metrics.
        
        Args:
            spike_probability: Probability of demand spike (0-1)
            confidence_score: Model confidence (0-1)
            demand_trend: Trend direction
        
        Returns:
            Risk level: "Low", "Moderate", or "High"
        """
        # High risk conditions
        if spike_probability > 0.7 or confidence_score < 0.6:
            return "High"
        
        # Moderate risk conditions
        if spike_probability > 0.5 or confidence_score < 0.75:
            return "Moderate"
        
        if demand_trend in ["Increasing", "Decreasing"]:
            return "Moderate"
        
        # Low risk - stable conditions
        return "Low"
    
    def _generate_business_recommendation(
        self,
        request: ForecastRequest,
        spike_probability: float,
        demand_trend: str,
        confidence_score: float
    ) -> str:
        """
        Generate actionable business recommendation based on forecast insights.
        
        Args:
            request: Original forecast request
            spike_probability: Probability of demand spike
            demand_trend: Trend direction
            confidence_score: Model confidence
        
        Returns:
            Business recommendation string
        """
        recommendations = []
        
        # Priority 1: High spike probability
        if spike_probability > 0.7:
            recommendations.append("Increase procurement and storage capacity.")
        
        # Priority 2: Low confidence
        if confidence_score < 0.6:
            recommendations.append("Forecast uncertain — consider additional data.")
        
        # Priority 3: Increasing demand with high season
        if demand_trend == "Increasing" and request.seasonal_index > 1.0:
            recommendations.append("Prepare supply chain for demand surge.")
        
        # Priority 4: Decreasing trend
        if demand_trend == "Decreasing":
            recommendations.append("Avoid overstocking and optimize inventory.")
        
        # Priority 5: Festival impact
        if request.festival_indicator and spike_probability > 0.5:
            recommendations.append("Festival period detected — ensure adequate stock levels.")
        
        # Default recommendation if none triggered
        if not recommendations:
            recommendations.append("Maintain current inventory strategy with regular monitoring.")
        
        # Return primary recommendation (first one)
        return recommendations[0]
    
    def generate_forecast(self, request: ForecastRequest) -> ForecastResponse:
        """
        Generate demand forecast based on input parameters.
        
        Args:
            request: Validated forecast request data
        
        Returns:
            ForecastResponse with prediction and metadata
        """
        # Call ML model
        prediction = self.model.predict(
            historical_demand=request.historical_monthly_demand,
            seasonal_index=request.seasonal_index,
            festival_indicator=request.festival_indicator,
            temperature_avg=request.temperature_avg
        )
        
        # Apply business rules and validation
        confidence = prediction["confidence_score"]
        
        # Adjust confidence based on data quality
        if len(request.historical_monthly_demand) < settings.MIN_HISTORICAL_DATA_POINTS:
            confidence *= 0.8  # Reduce confidence for insufficient data
        
        # Cap confidence at configured threshold if needed
        confidence = min(confidence, 1.0)
        
        # Business Intelligence Layer
        risk_level = self._assess_risk_level(
            spike_probability=prediction["spike_probability"],
            confidence_score=confidence,
            demand_trend=prediction["demand_trend"]
        )
        
        business_recommendation = self._generate_business_recommendation(
            request=request,
            spike_probability=prediction["spike_probability"],
            demand_trend=prediction["demand_trend"],
            confidence_score=confidence
        )
        
        # Build response
        response = ForecastResponse(
            predicted_next_30_days=prediction["predicted_next_30_days"],
            weekly_forecast=prediction["weekly_forecast"],
            demand_trend=prediction["demand_trend"],
            spike_probability=prediction["spike_probability"],
            confidence_score=round(confidence, 2),
            risk_level=risk_level,
            business_recommendation=business_recommendation
        )
        
        return response


# Service instance
_service_instance = None


def get_forecast_service() -> ForecastService:
    """Get or create the forecast service instance"""
    global _service_instance
    if _service_instance is None:
        _service_instance = ForecastService()
    return _service_instance
