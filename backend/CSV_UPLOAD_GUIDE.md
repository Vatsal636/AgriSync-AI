# CSV Upload API Guide

## Overview
The `/forecast-demand-csv` endpoint allows you to upload historical demand data via CSV file instead of typing arrays manually.

## Endpoint
```
POST /api/v1/forecast/forecast-demand-csv
```

## Request Format

### Multipart Form Data
The endpoint accepts both a CSV file and form parameters:

**File Upload:**
- **Field name:** `file`
- **File type:** CSV (.csv)
- **Content:** Monthly demand values

**Form Parameters:**
| Parameter | Type | Range | Description |
|-----------|------|-------|-------------|
| crop_type | string | - | Crop type (e.g., wheat, rice, tomato) |
| region | string | - | Geographic region |
| seasonal_index | float | 0.1-3.0 | Seasonal adjustment factor |
| festival_indicator | boolean | true/false | Festival approaching flag |
| temperature_avg | float | -20 to 60 | Average temperature (°C) |

## CSV Format

### Option 1: With Header
```csv
demand
1000
1200
1150
1300
1250
1400
```

### Option 2: Without Header
```csv
1000
1200
1150
1300
1250
1400
```

### Requirements
- **Minimum rows:** 3 data points
- **Values:** Non-negative numbers only
- **Format:** Single column (only first column is read)

## Example Usage

### cURL
```bash
curl -X POST "http://localhost:8000/api/v1/forecast/forecast-demand-csv" \
  -F "file=@sample_demand.csv" \
  -F "crop_type=wheat" \
  -F "region=Punjab" \
  -F "seasonal_index=1.15" \
  -F "festival_indicator=true" \
  -F "temperature_avg=28.5"
```

### Python (requests)
```python
import requests

url = "http://localhost:8000/api/v1/forecast/forecast-demand-csv"

# Form data
form_data = {
    'crop_type': 'wheat',
    'region': 'Punjab',
    'seasonal_index': '1.15',
    'festival_indicator': 'true',
    'temperature_avg': '28.5'
}

# File upload
with open('sample_demand.csv', 'rb') as f:
    files = {'file': ('sample_demand.csv', f, 'text/csv')}
    response = requests.post(url, data=form_data, files=files)

print(response.json())
```

### JavaScript (Fetch)
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);
formData.append('crop_type', 'wheat');
formData.append('region', 'Punjab');
formData.append('seasonal_index', '1.15');
formData.append('festival_indicator', 'true');
formData.append('temperature_avg', '28.5');

fetch('http://localhost:8000/api/v1/forecast/forecast-demand-csv', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

## Response Format
Same as `/forecast-demand` endpoint:

```json
{
  "predicted_next_30_days": 1828.20,
  "weekly_forecast": [420.55, 421.42, 524.61, 461.63],
  "demand_trend": "Increasing",
  "spike_probability": 0.85,
  "confidence_score": 0.92,
  "risk_level": "Moderate",
  "business_recommendation": "Prepare supply chain for demand surge."
}
```

## Error Handling

### Invalid File Type
```json
{
  "detail": "Invalid CSV data: File must be a CSV file"
}
```

### Non-numeric Values
```json
{
  "detail": "Invalid CSV data: Invalid numeric value in row 2: abc"
}
```

### Insufficient Data
```json
{
  "detail": "Invalid CSV data: CSV must contain at least 3 demand values, found 2"
}
```

### Negative Values
```json
{
  "detail": "Invalid CSV data: Demand values must be non-negative, found: -100"
}
```

## Testing
Run the test script:
```bash
python test_csv_upload.py
```

Tests include:
1. ✅ CSV with header
2. ✅ CSV without header
3. ✅ Invalid data validation

## Comparison: JSON vs CSV

### JSON Endpoint (Original)
- **Use when:** Integrating with APIs or programmatic access
- **Pros:** Structured, easy to validate, includes all fields
- **Format:** `POST /forecast-demand` with JSON body

### CSV Endpoint (New)
- **Use when:** Uploading data from Excel/spreadsheets
- **Pros:** User-friendly, works with exported files
- **Format:** `POST /forecast-demand-csv` with multipart form

Both endpoints:
- Use the same forecasting logic
- Return identical response structures
- Validate input data equally
- No logic duplication

## Implementation Notes
- **Parser:** Python `csv` module (no external dependencies)
- **Validation:** Reuses existing Pydantic `ForecastRequest` schema
- **Service:** Calls same `forecast_service.generate_forecast()`
- **Requirement:** `python-multipart` package (already installed)
