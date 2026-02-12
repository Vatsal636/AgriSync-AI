"""
Test Confidence Score Calculation Improvements

Demonstrates how confidence varies based on:
- Data quantity (length of historical data)
- Data stability (variance/CV)
- Trend consistency
"""
import httpx

def test_confidence(name, historical_data, seasonal=1.0, festival=False, temp=25.0):
    """Test confidence score for a specific scenario"""
    
    # Calculate statistics for display
    import statistics
    mean = statistics.mean(historical_data)
    stdev = statistics.stdev(historical_data) if len(historical_data) > 1 else 0
    cv = (stdev / mean * 100) if mean > 0 else 0
    
    response = httpx.post(
        "http://localhost:8000/api/v1/forecast/forecast-demand",
        json={
            "crop_type": "test",
            "region": "test",
            "historical_monthly_demand": historical_data,
            "seasonal_index": seasonal,
            "festival_indicator": festival,
            "temperature_avg": temp
        },
        timeout=10.0
    )
    
    if response.status_code == 200:
        result = response.json()
        
        print(f"\n{'='*70}")
        print(f"SCENARIO: {name}")
        print(f"{'='*70}")
        print(f"Historical Data: {historical_data}")
        print(f"  • Data Points: {len(historical_data)}")
        print(f"  • Mean: {mean:.2f}")
        print(f"  • Std Dev: {stdev:.2f}")
        print(f"  • CV: {cv:.1f}%")
        print(f"\n📊 Results:")
        print(f"  • Demand Trend: {result['demand_trend']}")
        print(f"  • Confidence Score: {result['confidence_score']:.0%} ⭐")
        print(f"  • Risk Level: {result['risk_level']}")
    else:
        print(f"❌ Error: {response.status_code}")


print("\n" + "="*70)
print("CONFIDENCE SCORE CALCULATION - COMPREHENSIVE TEST")
print("="*70)
print("\nTesting how confidence varies with data quality...")

# ============================================================================
# Test 1: Data Quantity Effect
# ============================================================================
print("\n" + "-"*70)
print("TEST GROUP 1: DATA QUANTITY (More Data = Higher Confidence)")
print("-"*70)

test_confidence(
    "Minimal Data (3 points) - PENALIZED",
    historical_data=[1000, 1010, 1005]
)

test_confidence(
    "Limited Data (4 points)",
    historical_data=[1000, 1010, 1005, 1020]
)

test_confidence(
    "Adequate Data (6 points)",
    historical_data=[1000, 1010, 1005, 1020, 1015, 1025]
)

test_confidence(
    "Good Data (8 points)",
    historical_data=[1000, 1010, 1005, 1020, 1015, 1025, 1030, 1020]
)

test_confidence(
    "Extensive Data (12 points) - REWARDED",
    historical_data=[1000, 1010, 1005, 1020, 1015, 1025, 1030, 1020, 1035, 1040, 1045, 1050]
)

# ============================================================================
# Test 2: Variance/Stability Effect
# ============================================================================
print("\n" + "-"*70)
print("TEST GROUP 2: DATA STABILITY (Low Variance = Higher Confidence)")
print("-"*70)

test_confidence(
    "Very Stable (CV < 10%) - HIGH CONFIDENCE",
    historical_data=[1000, 1005, 995, 1002, 998, 1003]
)

test_confidence(
    "Stable (CV ~ 15%)",
    historical_data=[1000, 1150, 900, 1100, 950, 1050]
)

test_confidence(
    "Moderate Volatility (CV ~ 30%)",
    historical_data=[1000, 1300, 800, 1200, 900, 1100]
)

test_confidence(
    "High Volatility (CV ~ 50%) - LOW CONFIDENCE",
    historical_data=[1000, 1500, 600, 1400, 700, 1300]
)

test_confidence(
    "Extreme Volatility (CV > 60%) - VERY LOW CONFIDENCE",
    historical_data=[1000, 2000, 500, 1800, 400, 1600]
)

# ============================================================================
# Test 3: Trend Consistency Effect
# ============================================================================
print("\n" + "-"*70)
print("TEST GROUP 3: TREND CONSISTENCY (Stable Trend = Higher Confidence)")
print("-"*70)

test_confidence(
    "No Trend / Flat (Very Consistent)",
    historical_data=[1000, 1000, 1000, 1000, 1000, 1000]
)

test_confidence(
    "Gentle Trend (+2% per month)",
    historical_data=[1000, 1020, 1040, 1061, 1082, 1104]
)

test_confidence(
    "Moderate Trend (+5% per month)",
    historical_data=[1000, 1050, 1103, 1158, 1216, 1276]
)

test_confidence(
    "Strong Trend (+15% per month) - UNCERTAIN",
    historical_data=[1000, 1150, 1323, 1521, 1749, 2011]
)

# ============================================================================
# Test 4: Combined Effects
# ============================================================================
print("\n" + "-"*70)
print("TEST GROUP 4: COMBINED EFFECTS (Real-World Scenarios)")
print("-"*70)

test_confidence(
    "Best Case: Long, Stable, Gentle Trend",
    historical_data=[1000, 1010, 1015, 1025, 1030, 1040, 1045, 1055, 1060, 1070, 1075, 1085]
)

test_confidence(
    "Good Case: Adequate Data, Low Variance",
    historical_data=[1000, 1005, 995, 1002, 998, 1003]
)

test_confidence(
    "Moderate Case: Limited Data, Some Volatility",
    historical_data=[1000, 1100, 950, 1050]
)

test_confidence(
    "Poor Case: Minimal Data, High Volatility",
    historical_data=[1000, 1500, 800]
)

test_confidence(
    "Worst Case: Very Volatile, Strong Trend, Limited Data",
    historical_data=[1000, 2000, 800, 2500]
)

# ============================================================================
# Summary
# ============================================================================
print("\n" + "="*70)
print("✅ CONFIDENCE SCORE TESTING COMPLETE")
print("="*70)
print("\n📊 Confidence Score Factors:")
print("  1. Data Quantity:  3 pts = Low | 6 pts = Med | 12+ pts = High")
print("  2. Stability (CV): <10% = High | 20% = Med | >50% = Low")
print("  3. Trend:          <2% = High | 5% = Med | >15% = Low")
print("\n🎯 Confidence Range: 50% (worst) to 98% (best)")
print("="*70 + "\n")
