"""
Test script for the demand forecasting API
"""
import httpx

# Test data
forecast_request = {
    "crop_type": "wheat",
    "region": "Punjab",
    "historical_monthly_demand": [1000, 1200, 1150, 1300, 1250, 1400],
    "seasonal_index": 1.15,
    "festival_indicator": True,
    "temperature_avg": 28.5
}

# Make request
print("Testing AgriSync AI Demand Forecasting API...")
print("=" * 60)

try:
    response = httpx.post(
        "http://localhost:8000/api/v1/forecast/forecast-demand",
        json=forecast_request,
        timeout=10.0
    )
    
    if response.status_code == 200:
        print("✅ API Request Successful!\n")
        result = response.json()
        
        print(f"Crop: {forecast_request['crop_type']}")
        print(f"Region: {forecast_request['region']}")
        print(f"Historical Data: {forecast_request['historical_monthly_demand']}")
        print(f"\n📊 FORECAST RESULTS:")
        print(f"  • Predicted Demand (30 days): {result['predicted_next_30_days']:.2f}")
        print(f"\n  📅 Weekly Breakdown:")
        for week, demand in enumerate(result['weekly_forecast'], 1):
            print(f"    Week {week}: {demand:.2f}")
        print(f"\n  • Total (sum of weeks): {sum(result['weekly_forecast']):.2f}")
        print(f"  • Demand Trend: {result['demand_trend']}")
        print(f"  • Spike Probability: {result['spike_probability']:.2%}")
        print(f"  • Confidence Score: {result['confidence_score']:.2%}")
        print(f"\n  🎯 Business Intelligence:")
        print(f"  • Risk Level: {result['risk_level']}")
        print(f"  • Recommendation: {result['business_recommendation']}")
    else:
        print(f"❌ API Error: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ Connection Error: {e}")
    print("\nMake sure the server is running:")
    print("  cd backend")
    print("  python -m uvicorn app.main:app --reload")
