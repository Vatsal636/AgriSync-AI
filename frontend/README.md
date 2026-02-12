# AgriSync AI - Demand Forecast Dashboard

Professional Next.js dashboard for agricultural demand forecasting with clean enterprise design.

## Features

### Input Options
- **Manual Entry**: Add historical demand values directly
- **CSV Upload**: Upload CSV files with demand data
- **Comprehensive Form**: Crop type, region, seasonal index, festival toggle, temperature

### Visualization & Analytics
- **Big Predicted Number**: Clear 30-day demand forecast
- **Weekly Line Chart**: Visual breakdown with Recharts
- **Trend Badge**: Color-coded demand trend indicator
- **Confidence Progress Bar**: Data quality score (50-98%)
- **Risk Level Indicator**: Low/Moderate/High risk assessment
- **Business Recommendation**: Actionable insights card

### Design
- ✅ Tailwind CSS for styling
- ✅ Recharts for data visualization
- ✅ Clean enterprise UI
- ✅ Modular component structure
- ✅ Responsive design
- ✅ Loading states
- ✅ Error handling

## Project Structure

```
frontend/
├── app/
│   ├── page.tsx           # Main dashboard page
│   ├── layout.tsx         # Root layout
│   └── globals.css        # Global styles
├── components/
│   ├── ForecastForm.tsx   # Input form with CSV upload
│   └── ForecastResults.tsx # Results visualization
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── next.config.mjs
```

## Installation

### Prerequisites
- Node.js 18+ installed
- Backend API running on `http://localhost:8000`

### Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start development server:**
   ```bash
   npm run dev
   ```

3. **Open browser:**
   ```
   http://localhost:3000
   ```

## Usage

### Manual Entry
1. Select "Manual Entry" mode
2. Fill in crop type and region
3. Enter historical monthly demand values (min 3)
4. Set seasonal index (0.1-3.0)
5. Toggle festival indicator
6. Enter average temperature (-20 to 60°C)
7. Click "Generate Forecast"

### CSV Upload
1. Select "CSV Upload" mode
2. Upload CSV file with demand values
3. Fill in other form fields
4. Click "Generate Forecast"

**CSV Format:**
```csv
demand
1000
1200
1150
1300
```

Or without header:
```csv
1000
1200
1150
1300
```

## API Integration

### Endpoints Used

**Manual Entry:**
```
POST http://localhost:8000/api/v1/forecast/forecast-demand
Content-Type: application/json
```

**CSV Upload:**
```
POST http://localhost:8000/api/v1/forecast/forecast-demand-csv
Content-Type: multipart/form-data
```

## Components

### ForecastForm
- Dual-mode input (manual/CSV)
- Form validation
- Loading states
- File upload handling

### ForecastResults
- Big predicted number display
- Weekly forecast line chart
- Confidence progress bar
- Risk level card
- Business recommendation display
- Trend badge with icons

## Technology Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **Icons**: Lucide React
- **HTTP Client**: Native Fetch API

## Build for Production

```bash
npm run build
npm start
```

## Environment Configuration

Create `.env.local` for custom API endpoint:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Update in `app/page.tsx`:
```typescript
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
```

## Features Breakdown

### Input Form
- ✅ Crop type text input
- ✅ Region text input
- ✅ Dynamic demand value array
- ✅ Add/remove demand values
- ✅ CSV file upload with preview
- ✅ Seasonal index slider
- ✅ Festival toggle switch
- ✅ Temperature input
- ✅ Form validation
- ✅ Loading spinner

### Results Display
- ✅ Large predicted demand number
- ✅ Trend badge (Increasing/Stable/Decreasing)
- ✅ Spike probability percentage
- ✅ Confidence score progress bar
- ✅ Color-coded confidence levels
- ✅ Risk level card with icon
- ✅ Weekly breakdown line chart
- ✅ Weekly values grid
- ✅ Business recommendation card
- ✅ Gradient backgrounds
- ✅ Shadow effects

## Design Philosophy

**Clarity over Fancy Animations**
- Clean, professional layout
- Intuitive navigation
- Clear data hierarchy
- Readable typography
- Subtle transitions
- Enterprise-grade UI

## Development

### Component Architecture
```
App (page.tsx)
├── ForecastForm
│   ├── Manual Input Mode
│   └── CSV Upload Mode
└── ForecastResults
    ├── Main Prediction Card
    ├── Confidence & Risk Cards
    ├── Weekly Chart
    └── Recommendation Card
```

### State Management
- React useState for form data
- Loading states
- Error handling
- Response data caching

## Future Enhancements

- [ ] Historical comparison charts
- [ ] Multiple crop comparison
- [ ] Export forecast reports (PDF)
- [ ] Save forecast history
- [ ] Regional comparison view
- [ ] Mobile responsive improvements
- [ ] Dark mode support

## License

Part of AgriSync AI Phase 1 © 2026
