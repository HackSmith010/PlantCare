// src/components/ResultCard.jsx - CORRECTED VERSION

import React from "react";
import {
  AlertTriangle,
  CheckCircle,
  Info,
  Lightbulb,
  Shield,
  FlaskConical,
} from "lucide-react";

const ResultCard = ({ result, onTryAgain }) => {
  if (!result) {
    return null;
  }

  const { confidence, details, class: className } = result;

  const getConfidenceColor = (conf) => {
    if (conf >= 0.9) return "text-emerald-600 bg-emerald-100";
    if (conf >= 0.7) return "text-yellow-600 bg-yellow-100";
    return "text-red-600 bg-red-100";
  };

  const getConfidenceIcon = (conf) => {
    if (conf >= 0.9) return <CheckCircle className="w-5 h-5" />;
    if (conf >= 0.7) return <Info className="w-5 h-5" />;
    return <AlertTriangle className="w-5 h-5" />;
  };

  // Fallback UI for when details are not found in the library
  if (!details) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-6 border border-red-200 text-center">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Analysis Complete
        </h2>
        <p className="text-lg font-medium text-red-700">
          Disease Detected: {className?.replace(/_/g, " ") || "Unknown"}
        </p>
        <p className="text-red-600 my-4">
          Could not retrieve detailed information from the library.
        </p>
        <button
          onClick={onTryAgain}
          className="bg-emerald-600 text-white px-6 py-3 rounded-lg hover:bg-emerald-700"
        >
          Analyze Another Image
        </button>
      </div>
    );
  }

  // Main UI for a successful result with details
  return (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-emerald-100">
      <div className="text-center mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Detection Result
        </h2>
        <div
          className={`inline-flex items-center space-x-2 px-4 py-2 rounded-full ${getConfidenceColor(
            confidence
          )}`}
        >
          {getConfidenceIcon(confidence)}
          <span className="font-semibold">
            {(confidence * 100).toFixed(2)}% Confidence
          </span>
        </div>
      </div>

      <div className="space-y-6">
        <div className="bg-gray-50 rounded-lg p-4">
          <p className="text-sm text-gray-600">{details.plant_name}</p>
          <p className="text-lg font-medium text-emerald-700">
            {details.disease_name}
          </p>
          <p className="text-sm text-gray-600 mt-2">{details.description}</p>
        </div>

        <div className="bg-red-50 rounded-lg p-4">
          <h3 className="font-semibold text-red-900 mb-3 flex items-center">
            <AlertTriangle className="w-5 h-5 mr-2 text-red-600" />
            Symptoms
          </h3>
          <ul className="space-y-2 text-red-800 text-sm list-disc list-inside">
            {details.symptoms.map((symptom, index) => (
              <li key={index}>{symptom}</li>
            ))}
          </ul>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-emerald-50 rounded-lg p-4">
            <h3 className="font-semibold text-emerald-900 mb-3 flex items-center">
              <Lightbulb className="w-5 h-5 mr-2 text-emerald-600" />
              Organic Treatments
            </h3>
            <ul className="space-y-2 text-emerald-800 text-sm list-disc list-inside">
              {details.organic_treatments.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>
          <div className="bg-yellow-50 rounded-lg p-4">
            <h3 className="font-semibold text-yellow-900 mb-3 flex items-center">
              <FlaskConical className="w-5 h-5 mr-2 text-yellow-600" />
              Chemical Treatments
            </h3>
            <ul className="space-y-2 text-yellow-800 text-sm list-disc list-inside">
              {details.chemical_treatments.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>
        </div>

        <div className="bg-blue-50 rounded-lg p-4">
          <h3 className="font-semibold text-blue-900 mb-3 flex items-center">
            <Shield className="w-5 h-5 mr-2 text-blue-600" />
            Prevention Plan
          </h3>
          <ul className="space-y-2 text-blue-800 text-sm list-disc list-inside">
            {details.prevention.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>
        </div>

        <div className="flex pt-4">
          <button
            onClick={onTryAgain}
            className="w-full bg-emerald-600 text-white px-6 py-3 rounded-lg hover:bg-emerald-700 transition-colors font-medium"
          >
            Analyze Another Image
          </button>
        </div>
      </div>
    </div>
  );
};

export default ResultCard;
