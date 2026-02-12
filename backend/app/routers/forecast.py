"""
Forecast API Router

Handles HTTP requests for demand forecasting endpoints.
Focuses on request/response handling and delegates business logic to services.
"""
import csv
import io
from fastapi import APIRouter, HTTPException, status, File, UploadFile, Form
from app.schemas.forecast import ForecastRequest, ForecastResponse
from app.services.forecast_service import get_forecast_service

router = APIRouter(
    prefix="/forecast",
    tags=["forecasting"]
)


@router.post(
    "/forecast-demand",
    response_model=ForecastResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate demand forecast",
    description="""
    Predict agricultural demand for the next 30 days based on:
    - Historical monthly demand data
    - Seasonal patterns and indices
    - Festival indicators
    - Temperature conditions
    
    Returns predicted demand, trend direction, spike probability, and confidence score.
    """
)
async def forecast_demand(request: ForecastRequest) -> ForecastResponse:
    """
    Generate a 30-day demand forecast for agricultural products.
    
    Args:
        request: Forecast request with historical data and external factors
    
    Returns:
        ForecastResponse with prediction and analysis
    
    Raises:
        HTTPException: If forecast generation fails
    """
    try:
        # Get service instance
        forecast_service = get_forecast_service()
        
        # Generate forecast
        response = forecast_service.generate_forecast(request)
        
        return response
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid input data: {str(e)}"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Forecast generation failed: {str(e)}"
        )


@router.post(
    "/forecast-demand-csv",
    response_model=ForecastResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate demand forecast from CSV file",
    description="""
    Upload a CSV file containing historical monthly demand values.
    
    CSV Format:
    - Single column with header 'demand' (or no header, just values)
    - Each row represents one month's demand
    - Minimum 3 rows required
    
    Additional parameters (crop_type, region, etc.) are provided as form data.
    
    Returns the same forecast response as /forecast-demand.
    """
)
async def forecast_demand_csv(
    file: UploadFile = File(..., description="CSV file with monthly demand data"),
    crop_type: str = Form(..., description="Type of crop (e.g., wheat, rice, tomato)"),
    region: str = Form(..., description="Region or market identifier"),
    seasonal_index: float = Form(..., description="Seasonal adjustment factor (0.1-3.0)", ge=0.1, le=3.0),
    festival_indicator: bool = Form(..., description="Whether a major festival is approaching"),
    temperature_avg: float = Form(..., description="Average temperature in Celsius (-20 to 60)", ge=-20.0, le=60.0)
) -> ForecastResponse:
    """
    Generate a 30-day demand forecast from uploaded CSV file.
    
    Args:
        file: CSV file containing historical monthly demand values
        crop_type: Type of agricultural product
        region: Geographic region
        seasonal_index: Seasonal adjustment factor
        festival_indicator: Festival flag
        temperature_avg: Average temperature
    
    Returns:
        ForecastResponse with prediction and analysis
    
    Raises:
        HTTPException: If CSV parsing or forecast generation fails
    """
    try:
        # Validate file type
        if not file.filename.endswith('.csv'):
            raise ValueError("File must be a CSV file")
        
        # Read and decode CSV file
        contents = await file.read()
        decoded = contents.decode('utf-8')
        
        # Parse CSV
        csv_reader = csv.reader(io.StringIO(decoded))
        historical_monthly_demand = []
        
        for i, row in enumerate(csv_reader):
            # Skip header row if it contains non-numeric data
            if i == 0:
                try:
                    float(row[0])
                except (ValueError, IndexError):
                    continue  # Skip header
            
            # Extract first column value
            if row and row[0].strip():
                try:
                    value = float(row[0].strip())
                    if value < 0:
                        raise ValueError(f"Demand values must be non-negative, found: {value}")
                    historical_monthly_demand.append(value)
                except ValueError as e:
                    raise ValueError(f"Invalid numeric value in row {i+1}: {row[0]}")
        
        # Validate minimum data points
        if len(historical_monthly_demand) < 3:
            raise ValueError(f"CSV must contain at least 3 demand values, found {len(historical_monthly_demand)}")
        
        # Create forecast request using extracted data
        forecast_request = ForecastRequest(
            crop_type=crop_type,
            region=region,
            historical_monthly_demand=historical_monthly_demand,
            seasonal_index=seasonal_index,
            festival_indicator=festival_indicator,
            temperature_avg=temperature_avg
        )
        
        # Generate forecast using existing service
        forecast_service = get_forecast_service()
        response = forecast_service.generate_forecast(forecast_request)
        
        return response
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid CSV data: {str(e)}"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"CSV forecast generation failed: {str(e)}"
        )


@router.get(
    "/health",
    status_code=status.HTTP_200_OK,
    summary="Health check",
    description="Check if the forecasting service is operational"
)
async def health_check():
    """Health check endpoint for forecasting service"""
    return {
        "status": "healthy",
        "service": "demand-forecasting",
        "model_loaded": get_forecast_service().model.is_trained
    }
