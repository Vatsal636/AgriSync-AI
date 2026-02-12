# AgriSync AI - Demand Forecasting Engine

Phase 1 of the AgriSync AI agricultural demand forecasting system.

## 🚀 Tech Stack

- **FastAPI** - Modern Python web framework
- **scikit-learn** - Machine learning (regression models)
- **Python 3.11** - Core language
- **Pydantic** - Data validation

## 📁 Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── routers/             # API endpoints
│   │   └── forecast.py      # Demand forecasting routes
│   ├── services/            # Business logic layer
│   │   └── forecast_service.py
│   ├── ml/                  # Machine learning models
│   │   └── forecast_model.py
│   ├── schemas/             # Pydantic schemas
│   │   └── forecast.py
│   └── core/                # Configuration
│       └── config.py
└── requirements.txt         # Python dependencies
```

## 🛠️ Installation

1. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

2. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

## 🏃 Running the Application

### Start the server
```bash
cd backend/app
python main.py
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

## 📖 API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎯 API Endpoints

### POST /api/v1/forecast/forecast-demand

Generate a 30-day demand forecast for agricultural products.

**Request Body:**
```json
{
  "crop_type": "wheat",
  "region": "Punjab",
  "historical_monthly_demand": [1000, 1200, 1150, 1300, 1250, 1400],
  "seasonal_index": 1.15,
  "festival_indicator": true,
  "temperature_avg": 28.5
}
```

**Response:**
```json
{
  "predicted_next_30_days": 1520.5,
  "demand_trend": "Increasing",
  "spike_probability": 0.72,
  "confidence_score": 0.85
}
```

### GET /api/v1/forecast/health

Health check for forecasting service

### GET /health

Application health check

## 🧠 Model Architecture

The forecasting engine uses:
- **Linear Regression** trained on synthetic seasonal data
- **Features**: Trend, seasonality (sin/cos encoding), temperature, festivals
- **Adjustments**: Seasonal index and festival indicators
- **Trend Analysis**: Based on historical data slope
- **Spike Detection**: Multi-factor probability calculation

## 🔧 Configuration

Edit `app/core/config.py` to adjust:
- Model confidence thresholds
- Forecast horizon
- Minimum data requirements

## 📊 Example Usage

```bash
curl -X POST "http://localhost:8000/api/v1/forecast/forecast-demand" \
  -H "Content-Type: application/json" \
  -d '{
    "crop_type": "tomato",
    "region": "Maharashtra",
    "historical_monthly_demand": [800, 950, 920, 1100, 1050],
    "seasonal_index": 1.25,
    "festival_indicator": true,
    "temperature_avg": 32.0
  }'
```

## 🎯 Phase 1 Features

✅ Demand forecasting for 30-day horizon  
✅ Trend analysis (Increasing/Stable/Decreasing)  
✅ Spike probability detection  
✅ Confidence scoring  
✅ Seasonal adjustment  
✅ Festival impact modeling  
✅ Temperature influence  

## 🚧 Future Phases

- Phase 2: Price prediction engine
- Phase 3: Market intelligence dashboard
- Phase 4: Real-time data integration

## 📝 Notes

- Model is pre-trained on synthetic data (loads at startup)
- No database required for Phase 1
- Lightweight and hackathon-optimized
- Production-ready modular architecture

---

Built with ❤️ for AgriSync AI
