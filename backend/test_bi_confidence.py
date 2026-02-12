import httpx

# Test low confidence triggering risk warning
r = httpx.post(
    'http://localhost:8000/api/v1/forecast/forecast-demand',
    json={
        'crop_type': 'test',
        'region': 'test',
        'historical_monthly_demand': [1000, 2000, 800],
        'seasonal_index': 1.0,
        'festival_indicator': False,
        'temperature_avg': 25
    },
    timeout=10
)

print("Low Confidence Scenario (3 points, volatile):")
print(f"  Confidence: {r.json()['confidence_score']:.0%}")
print(f"  Risk Level: {r.json()['risk_level']}")
print(f"  Recommendation: {r.json()['business_recommendation']}")
