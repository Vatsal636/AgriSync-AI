"""
Test Business Intelligence recommendations across different scenarios
"""
import httpx

def test_scenario(name, crop, region, historical, seasonal_index, festival, temp):
    """Test a specific BI scenario"""
    print(f"\n{'='*70}")
    print(f"SCENARIO: {name}")
    print(f"{'='*70}")
    
    response = httpx.post(
        "http://localhost:8000/api/v1/forecast/forecast-demand",
        json={
            "crop_type": crop,
            "region": region,
            "historical_monthly_demand": historical,
            "seasonal_index": seasonal_index,
            "festival_indicator": festival,
            "temperature_avg": temp
        },
        timeout=10.0
    )
    
    if response.status_code == 200:
        r = response.json()
        print(f"\n📊 FORECAST: {r['predicted_next_30_days']:.0f} | Trend: {r['demand_trend']}")
        print(f"   Spike: {r['spike_probability']:.0%} | Confidence: {r['confidence_score']:.0%}")
        print(f"\n🎯 BUSINESS INTELLIGENCE:")
        print(f"   Risk Level: {r['risk_level']}")
        print(f"   📝 {r['business_recommendation']}")
    else:
        print(f"❌ Error: {response.status_code}")

print("\n" + "="*70)
print("BUSINESS INTELLIGENCE RECOMMENDATIONS - COMPREHENSIVE TEST")
print("="*70)

# Scenario 1: High spike probability (>70%)
print("\n" + "-"*70)
print("Testing Priority 1: High Spike Probability")
print("-"*70)
test_scenario(
    "Very High Spike Risk",
    crop="onion",
    region="Maharashtra",
    historical=[1000, 1100, 1300, 1500, 1700, 2000],
    seasonal_index=1.5,  # >1.2 adds 0.3 to spike
    festival=True,       # adds 0.4 to spike
    temp=38.0            # >35 adds 0.2 to spike = 0.9 total
)

# Scenario 2: Low confidence
print("\n" + "-"*70)
print("Testing Priority 2: Low Confidence Warning")
print("-"*70)
test_scenario(
    "Insufficient Data",
    crop="potato",
    region="Bihar",
    historical=[500, 520, 480],  # Only 3 data points
    seasonal_index=1.0,
    festival=False,
    temp=22.0
)

# Scenario 3: Increasing + High Season
print("\n" + "-"*70)
print("Testing Priority 3: Demand Surge Preparation")
print("-"*70)
test_scenario(
    "Peak Season Growth",
    crop="mango",
    region="UP",
    historical=[800, 900, 1000, 1100, 1200],
    seasonal_index=1.3,
    festival=False,
    temp=28.0
)

# Scenario 4: Decreasing trend
print("\n" + "-"*70)
print("Testing Priority 4: Avoid Overstocking")
print("-"*70)
test_scenario(
    "Declining Demand",
    crop="cauliflower",
    region="Punjab",
    historical=[2000, 1800, 1600, 1400, 1200, 1000],
    seasonal_index=0.8,
    festival=False,
    temp=18.0
)

# Scenario 5: Festival with moderate spike
print("\n" + "-"*70)
print("Testing Priority 5: Festival Stock Advisory")
print("-"*70)
test_scenario(
    "Festival Period",
    crop="coconut",
    region="Kerala",
    historical=[600, 610, 605, 615, 620],
    seasonal_index=1.1,
    festival=True,
    temp=26.0
)

# Scenario 6: Low risk - stable conditions
print("\n" + "-"*70)
print("Testing Default: Maintain Strategy")
print("-"*70)
test_scenario(
    "Stable Market",
    crop="rice",
    region="West Bengal",
    historical=[1000, 1005, 995, 1000, 1002, 998],
    seasonal_index=1.0,
    festival=False,
    temp=25.0
)

# Scenario 7: Multiple risk factors
print("\n" + "-"*70)
print("Testing Complex: High Risk Scenario")
print("-"*70)
test_scenario(
    "Multiple Risk Factors",
    crop="chili",
    region="Andhra Pradesh",
    historical=[800, 1000, 1200],  # Limited data + strong growth
    seasonal_index=1.4,
    festival=True,
    temp=35.0
)

print("\n" + "="*70)
print("✅ Business Intelligence Testing Complete")
print("="*70)
print("\nRisk Level Distribution:")
print("  • High: Critical situations requiring immediate action")
print("  • Moderate: Situations requiring careful planning")
print("  • Low: Stable conditions with routine monitoring")
print()
