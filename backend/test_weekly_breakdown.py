"""
Comprehensive test for weekly forecast breakdown
Tests different scenarios: Increasing, Stable, Decreasing trends
"""
import httpx

def test_forecast(name, crop_type, region, historical_data, seasonal_index, festival, temp):
    """Test a specific forecast scenario"""
    print(f"\n{'='*70}")
    print(f"TEST: {name}")
    print(f"{'='*70}")
    
    request = {
        "crop_type": crop_type,
        "region": region,
        "historical_monthly_demand": historical_data,
        "seasonal_index": seasonal_index,
        "festival_indicator": festival,
        "temperature_avg": temp
    }
    
    try:
        response = httpx.post(
            "http://localhost:8000/api/v1/forecast/forecast-demand",
            json=request,
            timeout=10.0
        )
        
        if response.status_code == 200:
            result = response.json()
            
            print(f"\n📋 Input:")
            print(f"  Crop: {crop_type} | Region: {region}")
            print(f"  Historical: {historical_data}")
            print(f"  Seasonal Index: {seasonal_index} | Festival: {festival} | Temp: {temp}°C")
            
            print(f"\n📊 FORECAST:")
            print(f"  Total (30 days): {result['predicted_next_30_days']:.2f}")
            print(f"  Trend: {result['demand_trend']}")
            
            print(f"\n  📅 Weekly Breakdown:")
            for week, demand in enumerate(result['weekly_forecast'], 1):
                percentage = (demand / result['predicted_next_30_days']) * 100
                print(f"    Week {week}: {demand:>7.2f}  ({percentage:>5.1f}% of total)")
            
            print(f"\n  ✓ Sum of weeks: {sum(result['weekly_forecast']):.2f}")
            print(f"  ✓ Spike Probability: {result['spike_probability']:.0%}")
            print(f"  ✓ Confidence: {result['confidence_score']:.0%}")
            
            print(f"\n  🎯 Business Intelligence:")
            print(f"  • Risk Level: {result['risk_level']}")
            print(f"  • Recommendation: {result['business_recommendation']}")
        else:
            print(f"❌ API Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

print("\n" + "="*70)
print("WEEKLY FORECAST BREAKDOWN - TEST SUITE")
print("="*70)

# Test 1: Increasing Trend with Festival
test_forecast(
    "Increasing Trend + Festival",
    crop_type="wheat",
    region="Punjab",
    historical_data=[1000, 1200, 1150, 1300, 1250, 1400],
    seasonal_index=1.15,
    festival=True,
    temp=28.5
)

# Test 2: Stable Demand
test_forecast(
    "Stable Demand Pattern",
    crop_type="rice",
    region="Kerala",
    historical_data=[500, 505, 495, 500, 502, 498],
    seasonal_index=1.0,
    festival=False,
    temp=25.0
)

# Test 3: Decreasing Trend
test_forecast(
    "Decreasing Trend",
    crop_type="tomato",
    region="Maharashtra",
    historical_data=[1500, 1400, 1350, 1250, 1200, 1100],
    seasonal_index=0.9,
    festival=False,
    temp=30.0
)

# Test 4: High Season Peak with Festival
test_forecast(
    "Peak Season + Festival",
    crop_type="mango",
    region="Uttar Pradesh",
    historical_data=[800, 950, 1100, 1200],
    seasonal_index=1.35,
    festival=True,
    temp=35.0
)

print(f"\n{'='*70}")
print("✅ All tests completed!")
print(f"{'='*70}\n")
