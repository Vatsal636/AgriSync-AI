'use client';

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { TrendingUp, TrendingDown, Minus, AlertTriangle, CheckCircle, AlertCircle, Lightbulb } from 'lucide-react';
import { ForecastResponse } from '@/app/page';

interface ForecastResultsProps {
  data: ForecastResponse;
}

export default function ForecastResults({ data }: ForecastResultsProps) {
  // Prepare chart data
  const chartData = data.weekly_forecast.map((value, index) => ({
    week: `Week ${index + 1}`,
    demand: parseFloat(value.toFixed(2)),
  }));

  // Trend icon and color
  const getTrendBadge = () => {
    switch (data.demand_trend) {
      case 'Increasing':
        return {
          icon: <TrendingUp className="h-4 w-4" />,
          color: 'bg-green-100 text-green-800 border-green-200',
          label: 'Increasing',
        };
      case 'Decreasing':
        return {
          icon: <TrendingDown className="h-4 w-4" />,
          color: 'bg-red-100 text-red-800 border-red-200',
          label: 'Decreasing',
        };
      default:
        return {
          icon: <Minus className="h-4 w-4" />,
          color: 'bg-blue-100 text-blue-800 border-blue-200',
          label: 'Stable',
        };
    }
  };

  // Risk level badge
  const getRiskBadge = () => {
    switch (data.risk_level) {
      case 'Low':
        return {
          icon: <CheckCircle className="h-5 w-5" />,
          color: 'bg-green-50 border-green-200 text-green-700',
          label: 'Low Risk',
        };
      case 'High':
        return {
          icon: <AlertTriangle className="h-5 w-5" />,
          color: 'bg-red-50 border-red-200 text-red-700',
          label: 'High Risk',
        };
      default:
        return {
          icon: <AlertCircle className="h-5 w-5" />,
          color: 'bg-yellow-50 border-yellow-200 text-yellow-700',
          label: 'Moderate Risk',
        };
    }
  };

  const trendBadge = getTrendBadge();
  const riskBadge = getRiskBadge();

  return (
    <div className="space-y-6">
      {/* Main Prediction Card */}
      <div className="bg-white rounded-xl shadow-lg p-8">
        <div className="text-center">
          <p className="text-sm font-medium text-gray-600 mb-2">Predicted Demand (30 Days)</p>
          <p className="text-5xl font-bold text-gray-900 mb-4">
            {data.predicted_next_30_days.toLocaleString('en-US', { maximumFractionDigits: 2 })}
          </p>
          <div className="flex items-center justify-center gap-3">
            <span className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-sm font-medium border ${trendBadge.color}`}>
              {trendBadge.icon}
              {trendBadge.label}
            </span>
            <span className="text-gray-400">•</span>
            <span className="text-sm text-gray-600">
              Spike Probability: <span className="font-semibold">{(data.spike_probability * 100).toFixed(0)}%</span>
            </span>
          </div>
        </div>
      </div>

      {/* Confidence & Risk Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Confidence Score */}
        <div className="bg-white rounded-xl shadow-lg p-6">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Confidence Score</h3>
          <div className="mb-2">
            <div className="flex justify-between items-center mb-1">
              <span className="text-2xl font-bold text-gray-900">
                {(data.confidence_score * 100).toFixed(0)}%
              </span>
              <span className="text-xs text-gray-500">
                {data.confidence_score >= 0.8 ? 'High' : data.confidence_score >= 0.6 ? 'Moderate' : 'Low'}
              </span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-3 overflow-hidden">
              <div
                className={`h-3 rounded-full transition-all ${
                  data.confidence_score >= 0.8
                    ? 'bg-green-600'
                    : data.confidence_score >= 0.6
                    ? 'bg-yellow-500'
                    : 'bg-red-500'
                }`}
                style={{ width: `${data.confidence_score * 100}%` }}
              />
            </div>
          </div>
          <p className="text-xs text-gray-500 mt-2">
            Based on data quality, variance, and trend stability
          </p>
        </div>

        {/* Risk Level */}
        <div className="bg-white rounded-xl shadow-lg p-6">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Risk Assessment</h3>
          <div className={`flex items-center gap-3 p-4 rounded-lg border-2 ${riskBadge.color}`}>
            {riskBadge.icon}
            <div>
              <p className="font-semibold">{riskBadge.label}</p>
              <p className="text-xs opacity-80 mt-0.5">
                {data.risk_level === 'Low' && 'Stable forecast conditions'}
                {data.risk_level === 'Moderate' && 'Monitor market conditions'}
                {data.risk_level === 'High' && 'Requires immediate attention'}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Weekly Forecast Chart */}
      <div className="bg-white rounded-xl shadow-lg p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Weekly Breakdown</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
            <XAxis 
              dataKey="week" 
              stroke="#6b7280"
              style={{ fontSize: '12px' }}
            />
            <YAxis 
              stroke="#6b7280"
              style={{ fontSize: '12px' }}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: '#fff',
                border: '1px solid #e5e7eb',
                borderRadius: '8px',
                fontSize: '14px',
              }}
              formatter={(value: number) => [value.toLocaleString(), 'Demand']}
            />
            <Legend 
              wrapperStyle={{ fontSize: '14px' }}
            />
            <Line
              type="monotone"
              dataKey="demand"
              stroke="#16a34a"
              strokeWidth={3}
              dot={{ fill: '#16a34a', r: 5 }}
              activeDot={{ r: 7 }}
              name="Forecasted Demand"
            />
          </LineChart>
        </ResponsiveContainer>
        <div className="grid grid-cols-4 gap-4 mt-4">
          {data.weekly_forecast.map((value, index) => (
            <div key={index} className="text-center p-3 bg-gray-50 rounded-lg">
              <p className="text-xs text-gray-600 mb-1">Week {index + 1}</p>
              <p className="text-lg font-semibold text-gray-900">
                {value.toLocaleString('en-US', { maximumFractionDigits: 0 })}
              </p>
            </div>
          ))}
        </div>
      </div>

      {/* Business Recommendation */}
      <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-xl shadow-lg p-6 border border-blue-100">
        <div className="flex items-start gap-3">
          <div className="p-2 bg-blue-100 rounded-lg">
            <Lightbulb className="h-5 w-5 text-blue-600" />
          </div>
          <div className="flex-1">
            <h3 className="text-lg font-semibold text-gray-900 mb-2">Business Recommendation</h3>
            <p className="text-gray-700 leading-relaxed">{data.business_recommendation}</p>
          </div>
        </div>
      </div>
    </div>
  );
}
