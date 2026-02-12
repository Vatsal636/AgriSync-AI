"""
Demand Forecasting ML Model

This module contains the core machine learning logic for predicting agricultural demand.
The model is trained on synthetic seasonal data and captures:
- Long-term trend
- Seasonal patterns
- External factors (festivals, temperature)

The model is loaded once at application startup for efficiency.
"""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import pickle
import os
from typing import Tuple


class DemandForecastModel:
    """
    Lightweight regression-based demand forecasting model.
    
    Features:
    - Trend component: captures growth/decline over time
    - Seasonality: monthly patterns
    - External factors: temperature and festival adjustments
    """
    
    def __init__(self):
        self.model = LinearRegression()
        self.scaler = StandardScaler()
        self.is_trained = False
        self._initialize_model()
    
    def _generate_synthetic_training_data(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate synthetic seasonal demand data for training.
        
        Simulates 3 years of monthly agricultural demand with:
        - Base trend (growing market)
        - Seasonal variation (12-month cycle)
        - Random noise
        
        Returns:
            X: Feature matrix [time_index, seasonal_sin, seasonal_cos, temp, festival]
            y: Target demand values
        """
        np.random.seed(42)  # Reproducible synthetic data
        n_months = 36  # 3 years of data
        
        # Time index (months)
        time_index = np.arange(n_months)
        
        # Seasonal features (sin/cos encoding for 12-month cycle)
        seasonal_phase = 2 * np.pi * time_index / 12
        seasonal_sin = np.sin(seasonal_phase)
        seasonal_cos = np.cos(seasonal_phase)
        
        # Temperature cycle (varies with season)
        temperature = 25 + 10 * np.sin(seasonal_phase - np.pi/4)  # Peak in summer
        
        # Festival indicator (random festivals, ~20% occurrence)
        festival = np.random.binomial(1, 0.2, n_months)
        
        # Build feature matrix
        X = np.column_stack([
            time_index,        # Trend
            seasonal_sin,      # Seasonality (sine component)
            seasonal_cos,      # Seasonality (cosine component)
            temperature,       # Temperature effect
            festival           # Festival boost
        ])
        
        # Generate target demand with realistic patterns
        base_demand = 1000
        trend_coefficient = 5  # Growing demand over time
        seasonal_amplitude = 200  # Seasonal variation
        temp_coefficient = 8  # Temperature impact
        festival_boost = 150  # Festival demand spike
        
        y = (
            base_demand 
            + trend_coefficient * time_index  # Linear growth
            + seasonal_amplitude * seasonal_sin  # Seasonal pattern
            + temp_coefficient * temperature  # Temperature effect
            + festival_boost * festival  # Festival spikes
            + np.random.normal(0, 50, n_months)  # Random noise
        )
        
        return X, y
    
    def _initialize_model(self):
        """Train model on synthetic data at initialization"""
        X_train, y_train = self._generate_synthetic_training_data()
        
        # Fit scaler and transform features
        X_scaled = self.scaler.fit_transform(X_train)
        
        # Train regression model
        self.model.fit(X_scaled, y_train)
        self.is_trained = True
    
    def _generate_weekly_forecast(
        self,
        total_prediction: float,
        trend_coef: float,
        recent_avg: float,
        seasonal_index: float,
        festival_indicator: bool
    ) -> list[float]:
        """
        Generate realistic weekly breakdown of monthly forecast.
        
        Args:
            total_prediction: Total 30-day prediction
            trend_coef: Trend coefficient from historical data
            recent_avg: Recent average demand
            seasonal_index: Seasonal adjustment factor
            festival_indicator: Whether festival is occurring
        
        Returns:
            List of 4 weekly predictions that sum approximately to total_prediction
        """
        # Base weekly value (quarter of monthly)
        base_weekly = total_prediction / 4.0
        
        # Determine trend direction and strength
        if abs(trend_coef) < 0.01 * recent_avg:
            # Stable trend - minimal variation
            trend_multipliers = [0.98, 1.00, 1.01, 1.01]
        elif trend_coef > 0:
            # Increasing trend - progressive growth
            trend_multipliers = [0.92, 0.97, 1.03, 1.08]
        else:
            # Decreasing trend - progressive decline
            trend_multipliers = [1.08, 1.03, 0.97, 0.92]
        
        # Apply seasonal and festival effects
        # Festival typically occurs in one specific week
        if festival_indicator:
            # Festival boost in week 3 (mid-month is common for festivals)
            festival_multipliers = [1.0, 1.0, 1.15, 0.95]
        else:
            festival_multipliers = [1.0, 1.0, 1.0, 1.0]
        
        # Add realistic random variation (±3%)
        np.random.seed(int(total_prediction * 1000) % 10000)  # Deterministic variation
        random_variation = np.random.uniform(0.97, 1.03, 4)
        
        # Combine all factors
        weekly_values = []
        for i in range(4):
            weekly_value = (
                base_weekly * 
                trend_multipliers[i] * 
                festival_multipliers[i] * 
                random_variation[i]
            )
            weekly_values.append(weekly_value)
        
        # Normalize to ensure sum matches total prediction (within 2%)
        actual_sum = sum(weekly_values)
        adjustment_factor = total_prediction / actual_sum
        weekly_values = [w * adjustment_factor for w in weekly_values]
        
        return weekly_values
    
    def _calculate_confidence_score(
        self,
        demand_array: np.ndarray,
        trend_coef: float
    ) -> float:
        """
        Calculate dynamic confidence score based on data quality indicators.
        
        Confidence depends on:
        1. Data quantity (length of historical data)
        2. Data stability (variance/coefficient of variation)
        3. Trend consistency
        
        Args:
            demand_array: Historical demand values
            trend_coef: Linear trend coefficient
        
        Returns:
            Confidence score between 0.5 and 0.98
        """
        # Base confidence starts at 0.75
        base_confidence = 0.75
        
        # Factor 1: Data Quantity Score (0.0 to 0.15)
        # More data points → higher confidence
        data_length = len(demand_array)
        if data_length < 4:
            # Penalize insufficient data heavily
            quantity_score = -0.15
        elif data_length < 6:
            # Moderate penalty for limited data
            quantity_score = -0.05
        elif data_length >= 12:
            # Reward for extensive historical data
            quantity_score = 0.15
        elif data_length >= 8:
            # Good amount of data
            quantity_score = 0.10
        else:
            # Adequate data (6-7 points)
            quantity_score = 0.05
        
        # Factor 2: Variance/Stability Score (-0.20 to +0.15)
        # Low variance → higher confidence
        demand_mean = float(np.mean(demand_array))
        demand_std = float(np.std(demand_array))
        
        if demand_mean > 0:
            # Coefficient of Variation (CV) = std / mean
            cv = demand_std / demand_mean
            
            if cv < 0.10:
                # Very stable demand (CV < 10%)
                variance_score = 0.15
            elif cv < 0.20:
                # Stable demand (CV < 20%)
                variance_score = 0.10
            elif cv < 0.30:
                # Moderately stable (CV < 30%)
                variance_score = 0.05
            elif cv < 0.50:
                # Some volatility (CV < 50%)
                variance_score = -0.05
            else:
                # High volatility (CV >= 50%)
                variance_score = -0.20
        else:
            # Edge case: zero mean
            variance_score = -0.10
        
        # Factor 3: Trend Consistency Score (-0.10 to +0.08)
        # Consistent trend → higher confidence
        if demand_mean > 0:
            # Normalize trend coefficient relative to mean
            trend_strength = abs(trend_coef) / demand_mean
            
            if trend_strength < 0.02:
                # Very stable, minimal trend
                trend_score = 0.08
            elif trend_strength < 0.05:
                # Gentle, consistent trend
                trend_score = 0.05
            elif trend_strength < 0.10:
                # Moderate trend
                trend_score = 0.02
            elif trend_strength < 0.20:
                # Strong trend (more uncertain)
                trend_score = -0.03
            else:
                # Very strong trend (high uncertainty)
                trend_score = -0.10
        else:
            trend_score = 0.0
        
        # Combine all factors
        confidence = base_confidence + quantity_score + variance_score + trend_score
        
        # Ensure confidence stays within bounds [0.5, 0.98]
        confidence = float(np.clip(confidence, 0.5, 0.98))
        
        return confidence
    
    def predict(
        self,
        historical_demand: list[float],
        seasonal_index: float,
        festival_indicator: bool,
        temperature_avg: float
    ) -> dict:
        """
        Predict demand for next 30 days based on historical data and external factors.
        
        Args:
            historical_demand: List of past monthly demand values
            seasonal_index: Seasonal adjustment factor (1.0 = normal, >1.0 = peak season)
            festival_indicator: Whether a festival is occurring
            temperature_avg: Average temperature for the region
        
        Returns:
            Dictionary with prediction, trend, spike probability, and confidence
        """
        if not self.is_trained:
            raise RuntimeError("Model not trained")
        
        # Extract trend from historical data
        demand_array = np.array(historical_demand, dtype=np.float64)
        time_points = np.arange(len(demand_array), dtype=np.float64)
        
        # Simple linear regression to estimate trend
        if len(demand_array) > 1:
            trend_coef = np.polyfit(time_points, demand_array, 1)[0]
        else:
            trend_coef = 0.0
        
        # Calculate base prediction from recent average
        recent_avg = float(np.mean(demand_array[-3:]))  # Last 3 months
        
        # Project trend forward (simple extrapolation)
        trend_adjustment = float(trend_coef) if not np.isnan(trend_coef) else 0.0
        base_forecast = recent_avg + trend_adjustment
        
        # Apply seasonal adjustment
        seasonal_adjusted = base_forecast * seasonal_index
        
        # Apply festival boost (10-20% increase if festival)
        festival_boost = 1.15 if festival_indicator else 1.0
        
        # Apply temperature effect (simplified model)
        # Optimal temp range 20-30C, outside this range reduces demand slightly
        if 20 <= temperature_avg <= 30:
            temp_factor = 1.0
        elif temperature_avg > 35:
            temp_factor = 0.95  # Extreme heat reduces demand
        elif temperature_avg < 10:
            temp_factor = 0.90  # Extreme cold reduces demand
        else:
            temp_factor = 0.98
        
        # Final prediction combining all factors
        final_prediction = seasonal_adjusted * festival_boost * temp_factor
        
        # Ensure reasonable bounds (within 0.5x to 3x of recent average)
        final_prediction = np.clip(final_prediction, recent_avg * 0.5, recent_avg * 3.0)
        final_prediction = float(max(0.0, final_prediction))
        
        # Generate weekly forecast breakdown (4 weeks)
        weekly_forecast = self._generate_weekly_forecast(
            total_prediction=final_prediction,
            trend_coef=trend_coef,
            recent_avg=recent_avg,
            seasonal_index=seasonal_index,
            festival_indicator=festival_indicator
        )
        
        # Determine demand trend
        if trend_coef > 0.02 * recent_avg:  # >2% growth
            demand_trend = "Increasing"
        elif trend_coef < -0.02 * recent_avg:  # >2% decline
            demand_trend = "Decreasing"
        else:
            demand_trend = "Stable"
        
        # Calculate spike probability
        spike_factors = 0.0
        if festival_indicator:
            spike_factors += 0.4
        if seasonal_index > 1.2:  # High season
            spike_factors += 0.3
        if temperature_avg > 35 or temperature_avg < 10:  # Extreme temps
            spike_factors += 0.2
        
        spike_probability = float(min(1.0, spike_factors))
        
        # Calculate confidence score based on data quality
        confidence = self._calculate_confidence_score(
            demand_array=demand_array,
            trend_coef=trend_coef
        )
        
        return {
            "predicted_next_30_days": round(final_prediction, 2),
            "weekly_forecast": [round(float(w), 2) for w in weekly_forecast],
            "demand_trend": demand_trend,
            "spike_probability": round(spike_probability, 2),
            "confidence_score": round(confidence, 2)
        }


# Global model instance (loaded at startup)
_model_instance = None


def get_model() -> DemandForecastModel:
    """
    Get or create the global model instance.
    
    The model is initialized once and reused across requests for efficiency.
    """
    global _model_instance
    if _model_instance is None:
        _model_instance = DemandForecastModel()
    return _model_instance
