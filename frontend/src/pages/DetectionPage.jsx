import React, { useState } from "react";
import UploadCard from "../components/UploadCard";
import ResultCard from "../components/ResultCard";
import axios from "axios";
import LoadingSpinner from "../components/LoadingSpinner";
import { Scan, History } from "lucide-react";

const apiUrl = import.meta.env.VITE_API_BASE_URL

const DetectionPage = ({ onNavigate }) => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [error, setError] = useState(null);

  const handleImageUpload = (file) => {
    setSelectedFile(file);
    setImagePreview(URL.createObjectURL(file));
    setAnalysisResult(null);
    setError(null);
  };

  const handleRemoveImage = () => {
    setSelectedFile(null);
    setImagePreview(null);
    setAnalysisResult(null);
  };

  const handleAnalyze = async () => {
    if (!selectedFile) return;

    setIsAnalyzing(true);
    setAnalysisResult(null);
    setError(null);

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      const response = await axios.post(`${apiUrl}/api/predict`, formData);
      
      setAnalysisResult(response.data);

    } catch (err) {
      setError("Analysis failed. Please ensure the server is running and try again.");
      console.error(err);
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleTryAgain = () => {
    setSelectedFile(null);
    setImagePreview(null);
    setAnalysisResult(null);
    setIsAnalyzing(false);
    setError(null);
  };

  return (
    <div className="min-h-screen py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Plant Disease Detection
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Upload an image of your plant to get instant AI-powered disease
            diagnosis and treatment recommendations.
          </p>
        </div>

        <div className="space-y-8">
          {!analysisResult && !isAnalyzing && (
            <>
              <UploadCard
                onImageUpload={handleImageUpload}
                uploadedImage={imagePreview}
                onRemoveImage={handleRemoveImage}
              />

              {imagePreview && (
                <div className="text-center mt-6">
                  <button
                    onClick={handleAnalyze}
                    className="bg-emerald-600 text-white px-8 py-4 rounded-xl font-semibold hover:bg-emerald-700 transition-all duration-300 shadow-lg hover:shadow-xl flex items-center space-x-3 mx-auto group"
                  >
                    <Scan className="w-5 h-5 group-hover:scale-110 transition-transform" />
                    <span>Analyze Image</span>
                  </button>
                </div>
              )}
            </>
          )}

          {isAnalyzing && (
            <div className="bg-white rounded-xl shadow-lg p-8 border border-emerald-100">
              <LoadingSpinner message="Analyzing plant image..." />
              <div className="mt-6 text-center">
                <p className="text-gray-600">
                  Our AI is examining your plant image for signs of disease...
                </p>
              </div>
            </div>
          )}

          {error && (
            <div className="text-center text-red-500 font-medium">
              <p>{error}</p>
            </div>
          )}

          {analysisResult && (
            <ResultCard result={analysisResult} onTryAgain={handleTryAgain} />
          )}
        </div>

        {!analysisResult && !isAnalyzing && (
          <div className="mt-16 bg-gradient-to-br from-emerald-50 to-yellow-50 rounded-xl p-8 border border-emerald-100">
            <h2 className="text-2xl font-bold text-gray-900 mb-6 text-center">
              Tips for Better Results
            </h2>
            <div className="grid md:grid-cols-2 gap-6">
              <div className="space-y-3">
                <h3 className="font-semibold text-emerald-700">
                  📸 Photo Quality
                </h3>
                <ul className="space-y-1 text-gray-600 text-sm">
                  <li>• Use good lighting (natural light works best)</li>
                  <li>• Keep the camera steady and focused</li>
                  <li>• Avoid shadows on the leaf surface</li>
                </ul>
              </div>
              <div className="space-y-3">
                <h3 className="font-semibold text-emerald-700">
                  🍃 Subject Focus
                </h3>
                <ul className="space-y-1 text-gray-600 text-sm">
                  <li>• Capture affected leaves clearly</li>
                  <li>• Fill the frame with the plant material</li>
                  <li>• Show disease symptoms prominently</li>
                </ul>
              </div>
            </div>
          </div>
        )}

        <div className="mt-12 flex flex-col sm:flex-row gap-4 justify-center">
          <button
            onClick={() => onNavigate("library")}
            className="bg-white border-2 border-emerald-200 text-emerald-700 px-6 py-3 rounded-lg hover:bg-emerald-50 transition-colors font-medium flex items-center justify-center space-x-2"
          >
            <span>Browse Disease Library</span>
          </button>
        </div>
      </div>
    </div>
  );
};

export default DetectionPage;
