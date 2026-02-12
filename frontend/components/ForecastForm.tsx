'use client';

import { useState } from 'react';
import { Upload, Plus, X } from 'lucide-react';
import { ForecastRequest } from '@/app/page';

interface ForecastFormProps {
  onSubmit: (data: ForecastRequest) => void;
  onCSVSubmit: (file: File, formData: Omit<ForecastRequest, 'historical_monthly_demand'>) => void;
  loading: boolean;
}

export default function ForecastForm({ onSubmit, onCSVSubmit, loading }: ForecastFormProps) {
  const [inputMode, setInputMode] = useState<'manual' | 'csv'>('manual');
  const [csvFile, setCSVFile] = useState<File | null>(null);
  
  // Form fields
  const [cropType, setCropType] = useState('wheat');
  const [region, setRegion] = useState('Punjab');
  const [demandValues, setDemandValues] = useState<string[]>(['1000', '1200', '1150', '1300', '1250', '1400']);
  const [seasonalIndex, setSeasonalIndex] = useState('1.15');
  const [festivalIndicator, setFestivalIndicator] = useState(true);
  const [temperatureAvg, setTemperatureAvg] = useState('28.5');

  const addDemandValue = () => {
    setDemandValues([...demandValues, '']);
  };

  const removeDemandValue = (index: number) => {
    if (demandValues.length > 3) {
      setDemandValues(demandValues.filter((_, i) => i !== index));
    }
  };

  const updateDemandValue = (index: number, value: string) => {
    const newValues = [...demandValues];
    newValues[index] = value;
    setDemandValues(newValues);
  };

  const handleCSVChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file && file.name.endsWith('.csv')) {
      setCSVFile(file);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    const baseData = {
      crop_type: cropType,
      region: region,
      seasonal_index: parseFloat(seasonalIndex),
      festival_indicator: festivalIndicator,
      temperature_avg: parseFloat(temperatureAvg),
    };

    if (inputMode === 'csv' && csvFile) {
      onCSVSubmit(csvFile, baseData);
    } else {
      const historical_monthly_demand = demandValues
        .filter(v => v.trim() !== '')
        .map(v => parseFloat(v));
      
      onSubmit({
        ...baseData,
        historical_monthly_demand,
      });
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Crop Type */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Crop Type
        </label>
        <input
          type="text"
          value={cropType}
          onChange={(e) => setCropType(e.target.value)}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
          placeholder="e.g., wheat, rice"
          required
        />
      </div>

      {/* Region */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Region
        </label>
        <input
          type="text"
          value={region}
          onChange={(e) => setRegion(e.target.value)}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
          placeholder="e.g., Punjab, Maharashtra"
          required
        />
      </div>

      {/* Input Mode Toggle */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Historical Demand Data
        </label>
        <div className="flex gap-2 mb-3">
          <button
            type="button"
            onClick={() => setInputMode('manual')}
            className={`flex-1 py-2 px-4 rounded-lg font-medium transition-colors ${
              inputMode === 'manual'
                ? 'bg-green-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Manual Entry
          </button>
          <button
            type="button"
            onClick={() => setInputMode('csv')}
            className={`flex-1 py-2 px-4 rounded-lg font-medium transition-colors ${
              inputMode === 'csv'
                ? 'bg-green-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            CSV Upload
          </button>
        </div>

        {inputMode === 'manual' ? (
          <div className="space-y-2">
            {demandValues.map((value, index) => (
              <div key={index} className="flex gap-2">
                <input
                  type="number"
                  value={value}
                  onChange={(e) => updateDemandValue(index, e.target.value)}
                  className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent text-sm"
                  placeholder={`Month ${index + 1}`}
                  min="0"
                  step="0.01"
                  required
                />
                {demandValues.length > 3 && (
                  <button
                    type="button"
                    onClick={() => removeDemandValue(index)}
                    className="p-2 text-red-600 hover:bg-red-50 rounded-lg"
                  >
                    <X className="h-4 w-4" />
                  </button>
                )}
              </div>
            ))}
            <button
              type="button"
              onClick={addDemandValue}
              className="w-full py-2 px-4 border-2 border-dashed border-gray-300 rounded-lg text-sm text-gray-600 hover:border-green-500 hover:text-green-600 transition-colors flex items-center justify-center gap-2"
            >
              <Plus className="h-4 w-4" />
              Add More Months
            </button>
            <p className="text-xs text-gray-500">Minimum 3 data points required</p>
          </div>
        ) : (
          <div>
            <label
              htmlFor="csv-upload"
              className="flex flex-col items-center justify-center w-full h-32 border-2 border-gray-300 border-dashed rounded-lg cursor-pointer bg-gray-50 hover:bg-gray-100 transition-colors"
            >
              <div className="flex flex-col items-center justify-center pt-5 pb-6">
                <Upload className="h-8 w-8 text-gray-400 mb-2" />
                <p className="text-sm text-gray-600 font-medium">
                  {csvFile ? csvFile.name : 'Click to upload CSV'}
                </p>
                <p className="text-xs text-gray-500 mt-1">CSV file with demand values</p>
              </div>
              <input
                id="csv-upload"
                type="file"
                accept=".csv"
                onChange={handleCSVChange}
                className="hidden"
                required={inputMode === 'csv'}
              />
            </label>
          </div>
        )}
      </div>

      {/* Seasonal Index */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Seasonal Index
        </label>
        <input
          type="number"
          value={seasonalIndex}
          onChange={(e) => setSeasonalIndex(e.target.value)}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
          min="0.1"
          max="3.0"
          step="0.01"
          required
        />
        <p className="text-xs text-gray-500 mt-1">Range: 0.1 - 3.0 (1.0 = normal)</p>
      </div>

      {/* Festival Toggle */}
      <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
        <div>
          <label className="text-sm font-medium text-gray-700">Festival Approaching</label>
          <p className="text-xs text-gray-500">Major festival in next 30 days</p>
        </div>
        <button
          type="button"
          onClick={() => setFestivalIndicator(!festivalIndicator)}
          className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
            festivalIndicator ? 'bg-green-600' : 'bg-gray-300'
          }`}
        >
          <span
            className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
              festivalIndicator ? 'translate-x-6' : 'translate-x-1'
            }`}
          />
        </button>
      </div>

      {/* Temperature */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Average Temperature (°C)
        </label>
        <input
          type="number"
          value={temperatureAvg}
          onChange={(e) => setTemperatureAvg(e.target.value)}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
          min="-20"
          max="60"
          step="0.1"
          required
        />
        <p className="text-xs text-gray-500 mt-1">Range: -20°C to 60°C</p>
      </div>

      {/* Submit Button */}
      <button
        type="submit"
        disabled={loading}
        className="w-full py-3 px-6 bg-green-600 hover:bg-green-700 disabled:bg-gray-400 text-white font-semibold rounded-lg transition-colors flex items-center justify-center gap-2"
      >
        {loading ? (
          <>
            <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent"></div>
            Generating...
          </>
        ) : (
          'Generate Forecast'
        )}
      </button>
    </form>
  );
}
