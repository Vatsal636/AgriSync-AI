'use client';

import { useState } from 'react';
import ForecastForm from '@/components/ForecastForm';
import ForecastResults from '@/components/ForecastResults';
import { TrendingUp, Sprout } from 'lucide-react';

export interface ForecastResponse {
  predicted_next_30_days: number;
  weekly_forecast: number[];
  demand_trend: 'Increasing' | 'Stable' | 'Decreasing';
  spike_probability: number;
  confidence_score: number;
  risk_level: 'Low' | 'Moderate' | 'High';
  business_recommendation: string;
}

export interface ForecastRequest {
  crop_type: string;
  region: string;
  historical_monthly_demand: number[];
  seasonal_index: number;
  festival_indicator: boolean;
  temperature_avg: number;
}

export default function Home() {
  const [forecastData, setForecastData] = useState<ForecastResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleForecast = async (data: ForecastRequest) => {
    setLoading(true);
    setError(null);
    setForecastData(null);

    try {
      const response = await fetch('http://localhost:8000/api/v1/forecast/forecast-demand', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Forecast generation failed');
      }

      const result = await response.json();
      setForecastData(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  const handleCSVForecast = async (file: File, formData: Omit<ForecastRequest, 'historical_monthly_demand'>) => {
    setLoading(true);
    setError(null);
    setForecastData(null);

    try {
      const formDataObj = new FormData();
      formDataObj.append('file', file);
      formDataObj.append('crop_type', formData.crop_type);
      formDataObj.append('region', formData.region);
      formDataObj.append('seasonal_index', formData.seasonal_index.toString());
      formDataObj.append('festival_indicator', formData.festival_indicator.toString());
      formDataObj.append('temperature_avg', formData.temperature_avg.toString());

      const response = await fetch('http://localhost:8000/api/v1/forecast/forecast-demand-csv', {
        method: 'POST',
        body: formDataObj,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'CSV forecast generation failed');
      }

      const result = await response.json();
      setForecastData(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-green-50 via-white to-blue-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-green-100 rounded-lg">
              <Sprout className="h-8 w-8 text-green-600" />
            </div>
            <div>
              <h1 className="text-3xl font-bold text-gray-900">AgriSync AI</h1>
              <p className="text-sm text-gray-600">Demand Forecasting Dashboard</p>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Input Form */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-xl shadow-lg p-6 sticky top-8">
              <div className="flex items-center gap-2 mb-6">
                <TrendingUp className="h-5 w-5 text-green-600" />
                <h2 className="text-xl font-semibold text-gray-900">Forecast Input</h2>
              </div>
              <ForecastForm 
                onSubmit={handleForecast}
                onCSVSubmit={handleCSVForecast}
                loading={loading}
              />
            </div>
          </div>

          {/* Right Column - Results */}
          <div className="lg:col-span-2">
            {error && (
              <div className="bg-red-50 border border-red-200 rounded-xl p-4 mb-6">
                <p className="text-red-800 font-medium">Error</p>
                <p className="text-red-600 text-sm mt-1">{error}</p>
              </div>
            )}

            {loading && (
              <div className="bg-white rounded-xl shadow-lg p-12 text-center">
                <div className="inline-block animate-spin rounded-full h-12 w-12 border-4 border-green-200 border-t-green-600"></div>
                <p className="text-gray-600 mt-4 font-medium">Generating forecast...</p>
              </div>
            )}

            {!loading && !error && !forecastData && (
              <div className="bg-white rounded-xl shadow-lg p-12 text-center">
                <div className="inline-flex items-center justify-center w-16 h-16 bg-gray-100 rounded-full mb-4">
                  <TrendingUp className="h-8 w-8 text-gray-400" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-2">Ready to Forecast</h3>
                <p className="text-gray-600">Enter your data and click Generate Forecast to see predictions</p>
              </div>
            )}

            {forecastData && !loading && (
              <ForecastResults data={forecastData} />
            )}
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="mt-16 border-t border-gray-200 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-sm text-gray-500">
            AgriSync AI - Phase 1 Demand Forecasting Engine © 2026
          </p>
        </div>
      </footer>
    </main>
  );
}
