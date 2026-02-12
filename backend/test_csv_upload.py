"""
Test script for CSV upload endpoint
"""
import requests

# API endpoint
BASE_URL = "http://localhost:8000/api/v1/forecast"

def test_csv_upload():
    """Test the CSV upload forecast endpoint"""
    
    # Prepare form data
    form_data = {
        'crop_type': 'wheat',
        'region': 'Punjab',
        'seasonal_index': '1.15',
        'festival_indicator': 'true',
        'temperature_avg': '28.5'
    }
    
    # Prepare file
    with open('sample_demand.csv', 'rb') as f:
        files = {'file': ('sample_demand.csv', f, 'text/csv')}
        
        # Make request
        response = requests.post(
            f"{BASE_URL}/forecast-demand-csv",
            data=form_data,
            files=files
        )
    
    # Check response
    if response.status_code == 200:
        print("CSV Upload Test - SUCCESS")
        print("-" * 50)
        data = response.json()
        print(f"Predicted Demand (30 days): {data['predicted_next_30_days']:.2f}")
        print(f"Confidence Score: {data['confidence_score']:.1%}")
        print(f"Demand Trend: {data['demand_trend']}")
        print(f"Risk Level: {data['risk_level']}")
        print(f"\nWeekly Breakdown:")
        for i, week in enumerate(data['weekly_forecast'], 1):
            print(f"  Week {i}: {week:.2f}")
        print(f"\nBusiness Recommendation:")
        print(f"  {data['business_recommendation']}")
    else:
        print(f"CSV Upload Test - FAILED")
        print(f"Status Code: {response.status_code}")
        print(f"Error: {response.json()}")


def test_csv_without_header():
    """Test CSV file without header (just values)"""
    
    # Create CSV without header
    with open('sample_demand_no_header.csv', 'w') as f:
        f.write("1500\n1600\n1550\n1700\n1650\n1750\n")
    
    form_data = {
        'crop_type': 'rice',
        'region': 'West Bengal',
        'seasonal_index': '1.25',
        'festival_indicator': 'false',
        'temperature_avg': '32.0'
    }
    
    with open('sample_demand_no_header.csv', 'rb') as f:
        files = {'file': ('sample_demand_no_header.csv', f, 'text/csv')}
        
        response = requests.post(
            f"{BASE_URL}/forecast-demand-csv",
            data=form_data,
            files=files
        )
    
    if response.status_code == 200:
        print("\n" + "=" * 50)
        print("CSV Without Header Test - SUCCESS")
        print("-" * 50)
        data = response.json()
        print(f"Predicted Demand (30 days): {data['predicted_next_30_days']:.2f}")
        print(f"Confidence Score: {data['confidence_score']:.1%}")
        print(f"Risk Level: {data['risk_level']}")
    else:
        print(f"\nCSV Without Header Test - FAILED")
        print(f"Status Code: {response.status_code}")
        print(f"Error: {response.json()}")


def test_invalid_csv():
    """Test error handling with invalid CSV"""
    
    # Create invalid CSV
    with open('invalid_demand.csv', 'w') as f:
        f.write("demand\nabc\n200\n")
    
    form_data = {
        'crop_type': 'tomato',
        'region': 'Maharashtra',
        'seasonal_index': '1.1',
        'festival_indicator': 'false',
        'temperature_avg': '30.0'
    }
    
    with open('invalid_demand.csv', 'rb') as f:
        files = {'file': ('invalid_demand.csv', f, 'text/csv')}
        
        response = requests.post(
            f"{BASE_URL}/forecast-demand-csv",
            data=form_data,
            files=files
        )
    
    if response.status_code == 400:
        print("\n" + "=" * 50)
        print("Invalid CSV Test - SUCCESS (Error properly handled)")
        print("-" * 50)
        print(f"Error Message: {response.json()['detail']}")
    else:
        print(f"\nInvalid CSV Test - UNEXPECTED")
        print(f"Status Code: {response.status_code}")


if __name__ == "__main__":
    print("Testing CSV Upload Endpoint")
    print("=" * 50)
    
    try:
        test_csv_upload()
        test_csv_without_header()
        test_invalid_csv()
        
        print("\n" + "=" * 50)
        print("All CSV upload tests completed!")
    except requests.exceptions.ConnectionError:
        print("\nERROR: Could not connect to server")
        print("Make sure the server is running: uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\nTest failed with error: {e}")
