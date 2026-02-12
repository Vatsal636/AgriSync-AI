# AgriSync AI - Dashboard Quick Start

## 🚀 Start Both Servers

### Terminal 1: Backend API
```powershell
cd E:/Projects/AgroAI/backend
E:/Projects/AgroAI/.venv/Scripts/python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
✅ Backend: http://localhost:8000  
📚 API Docs: http://localhost:8000/docs

### Terminal 2: Frontend Dashboard
```powershell
cd E:/Projects/AgroAI/frontend
npm run dev
```
✅ Dashboard: http://localhost:3000

---

## 🧪 Quick Test

1. Open http://localhost:3000
2. Use default values or upload `sample_demand.csv`
3. Click "Generate Forecast"
4. ✅ See results with charts and recommendations

---

## 📦 Project Structure

```
backend/         → FastAPI API (Port 8000)
frontend/        → Next.js Dashboard (Port 3000)
```

---

## ✨ Features

✅ Manual demand entry  
✅ CSV file upload  
✅ Big prediction number  
✅ Weekly line chart  
✅ Confidence progress bar  
✅ Risk level indicator  
✅ Business recommendations  
✅ Clean enterprise UI  

**Status:** Phase 1 Complete & Production Ready
