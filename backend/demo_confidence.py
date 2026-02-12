"""
Quick Confidence Score Demonstration
Shows extreme and typical cases
"""
import httpx

def quick_test(desc, data, seasonal=1.0):
    """Quick confidence test"""
    r = httpx.post(
        "http://localhost:8000/api/v1/forecast/forecast-demand",
        json={
            "crop_type": "test",
            "region": "test",
            "historical_monthly_demand": data,
            "seasonal_index": seasonal,
            "festival_indicator": False,
            "temperature_avg": 25.0
        },
        timeout=10
    )
    result = r.json()
    
    import statistics
    mean = statistics.mean(data)
    stdev = statistics.stdev(data) if len(data) > 1 else 0
    cv = (stdev / mean * 100) if mean > 0 else 0
    
    print(f"\n{desc}")
    print(f"  Data: {len(data)} points | CV: {cv:.1f}% | Trend: {result['demand_trend']}")
    print(f"  >> Confidence: {result['confidence_score']:.0%}")

print("="*70)
print("CONFIDENCE SCORE - KEY EXAMPLES")
print("="*70)

print("\n[WORST CASE] 50% confidence")
print("-"*70)
quick_test(
    "Minimal data + extreme volatility",
    [1000, 2000, 500]
)
quick_test(
    "Limited data + strong erratic trend",
    [500, 1500, 800, 2000]
)

print("\n[LOW] 60-70% confidence")
print("-"*70)
quick_test(
    "High volatility with adequate data",
    [1000, 2000, 500, 1800, 400, 1600]
)
quick_test(
    "Extreme trend with limited data",
    [1000, 1500, 2250, 3375]
)

print("\n[MODERATE] 80-85% confidence")
print("-"*70)
quick_test(
    "Minimal data but stable",
    [1000, 1010, 1005]
)
quick_test(
    "Adequate data with some volatility",
    [1000, 1150, 900, 1100, 950, 1050]
)

print("\n[HIGH] 90-95% confidence")
print("-"*70)
quick_test(
    "Good data with low variance",
    [1000, 1020, 1010, 1030, 1025, 1035, 1040, 1045]
)
quick_test(
    "Adequate stable data",
    [1000, 1005, 995, 1002, 998, 1003]
)

print("\n[EXCELLENT] 98% confidence")
print("-"*70)
quick_test(
    "Extensive data + very stable",
    [1000, 1005, 995, 1002, 998, 1003, 1001, 999, 1004, 996, 1002, 1000]
)
quick_test(
    "Perfect stability",
    [1000] * 12
)

print("\n" + "="*70)
print("CONFIDENCE SCORE SUMMARY")
print("="*70)
print("Range: 50% (worst) -> 98% (best)")
print("\nKey Factors:")
print("  - More data points (3->12) = +30% confidence")
print("  - Lower variance (CV 60%->0%) = +35% confidence")  
print("  - Stable trend (<5%) = +13% confidence")
print("\nConfidence reflects forecast reliability based on data quality.")
print("="*70 + "\n")
