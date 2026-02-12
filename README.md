# AgriSync AI - Demand Forecasting Platform

**Phase 1 Complete** ✅ Production-Ready Agricultural Demand Forecasting System

AI-powered demand forecasting engine for agricultural markets with professional dashboard interface.

![Version](https://img.shields.io/badge/version-1.0.0-green)
![Python](https://img.shields.io/badge/python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green)
![Next.js](https://img.shields.io/badge/Next.js-14.2-black)

---

## 🚀 Quick Start

### Start Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Start Dashboard
```bash
cd frontend
npm install
npm run dev
```

**Access:**
- 🌐 Dashboard: http://localhost:3000
- 📚 API Docs: http://localhost:8000/docs
- 🔌 Backend: http://localhost:8000

---

## ✨ Features

### 🎯 Core Forecasting
- **30-Day Predictions** - ML-powered demand forecasting
- **Weekly Breakdown** - 4-week granular predictions
- **Trend Analysis** - Increasing/Stable/Decreasing patterns
- **Spike Detection** - Probability of demand surges

### 🧠 Intelligence Layer
- **Dynamic Confidence Scoring** - 50-98% range based on data quality
- **Risk Assessment** - Low/Moderate/High risk levels
- **Business Recommendations** - Actionable insights
- **Multi-Factor Analysis** - Data quantity, variance, trend stability

### 📊 Professional Dashboard
- **Dual Input Modes** - Manual entry or CSV upload
- **Interactive Charts** - Weekly forecast visualization (Recharts)
- **Real-Time Validation** - Form validation and error handling
- **Enterprise UI** - Clean, professional Tailwind design
- **Responsive Layout** - Works on all screen sizes

---

## 🏗️ Architecture

```
AgriSync AI
│
├── backend/              # FastAPI REST API
│   ├── app/
│   │   ├── main.py      # Application entry
│   │   ├── routers/     # API endpoints
│   │   ├── services/    # Business logic
│   │   ├── ml/          # ML models
│   │   ├── schemas/     # Pydantic models
│   │   └── core/        # Configuration
│   └── requirements.txt
│
└── frontend/            # Next.js Dashboard
    ├── app/             # App router pages
    ├── components/      # React components
    │   ├── ForecastForm.tsx
    │   └── ForecastResults.tsx
    └── package.json
```

---

## 📡 API Endpoints

### POST `/api/v1/forecast/forecast-demand`
Generate forecast from JSON data.

**Request:**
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

### POST `/api/v1/forecast/forecast-demand-csv`
Generate forecast from CSV upload.

**Form Data:**
- `file`: CSV file with demand values
- `crop_type`, `region`, `seasonal_index`, `festival_indicator`, `temperature_avg`

**Response:**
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

---

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **scikit-learn** - Machine learning library
- **Pydantic** - Data validation
- **NumPy** - Numerical computing
- **Python 3.13** - Latest Python version

### Frontend
- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first styling
- **Recharts** - Data visualization
- **Lucide React** - Icon library

---

## 📈 ML Model Features

- **Synthetic Training Data** - 36 months of seasonal patterns
- **Trend Extrapolation** - Linear regression forecasting
- **Seasonal Adjustment** - Index-based modifications
- **Festival Impact** - Event-driven demand spikes
- **Temperature Factors** - Weather-aware predictions
- **Confidence Scoring** - Multi-factor data quality assessment

---

## 🧪 Testing

### Backend Tests
```bash
cd backend
python test_api.py
python test_weekly_breakdown.py
python test_business_intelligence.py
python test_confidence_scores.py
python test_csv_upload.py
```

### Frontend
Open http://localhost:3000 and test:
1. Manual entry with default values
2. CSV upload with `sample_demand.csv`
3. View results with charts

---

## 📚 Documentation

- [`backend/README.md`](backend/README.md) - Backend API documentation
- [`backend/CSV_UPLOAD_GUIDE.md`](backend/CSV_UPLOAD_GUIDE.md) - CSV upload guide
- [`backend/WEEKLY_FORECAST_UPGRADE.md`](backend/WEEKLY_FORECAST_UPGRADE.md) - Weekly forecast feature
- [`backend/BUSINESS_INTELLIGENCE.md`](backend/BUSINESS_INTELLIGENCE.md) - BI layer documentation
- [`frontend/README.md`](frontend/README.md) - Dashboard documentation
- [`frontend/QUICKSTART.md`](frontend/QUICKSTART.md) - Quick start guide

---

## 🎯 Use Cases

- **Agricultural Markets** - Crop demand forecasting
- **Supply Chain Planning** - Inventory optimization
- **Pricing Strategy** - Demand-based pricing
- **Risk Management** - Market volatility assessment
- **Business Intelligence** - Data-driven decisions

---

## 🔧 Configuration

### Backend
Edit `backend/app/core/config.py`:
```python
class Settings(BaseSettings):
    APP_NAME: str = "AgriSync AI"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"
```

### Frontend
Create `frontend/.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 🚀 Deployment

### Backend (Production)
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend (Production)
```bash
npm run build
npm start
```

### Docker (Coming Soon)
```bash
docker-compose up
```

---

## 📊 Project Status

- ✅ **Phase 1 Complete** - Core forecasting engine
- ✅ **Weekly Breakdown** - Granular predictions
- ✅ **Business Intelligence** - Risk & recommendations
- ✅ **Dynamic Confidence** - Data quality scoring
- ✅ **CSV Upload** - File-based input
- ✅ **Professional Dashboard** - Next.js UI

### Future Roadmap
- [ ] User authentication
- [ ] Database integration (PostgreSQL)
- [ ] Historical data comparison
- [ ] Multiple crop comparison
- [ ] Export reports (PDF/Excel)
- [ ] Real-time data integration
- [ ] Mobile app

---

## 🤝 Contributing

Contributions welcome! Please follow:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'feat: Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

Copyright © 2026 AgriSync AI. All rights reserved.

---

## 👥 Team

Built with ❤️ for agricultural innovation.

---

## 📞 Support

- 📧 Issues: [GitHub Issues](https://github.com/Vatsal636/AgriSync-AI/issues)
- 📚 Wiki: [Project Wiki](https://github.com/Vatsal636/AgriSync-AI/wiki)

---

**Made with Python 🐍, FastAPI ⚡, Next.js ⚛️, and lots of ☕**
