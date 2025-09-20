import React, { useState, useEffect } from "react";
import axios from "axios";
import DiseaseCard from "../components/DiseaseCard";
import { Search, X, Shield, FlaskConical, AlertTriangle } from "lucide-react";

const apiUrl = import.meta.env.VITE_API_BASE_URL

const DiseaseLibrary = () => {
  const [diseases, setDiseases] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedDisease, setSelectedDisease] = useState(null); 

  useEffect(() => {
    const fetchDiseases = async () => {
      setIsLoading(true);
      setError(null);
      try {
        const response = await axios.get(`${apiUrl}/api/library`, {
          params: { q: searchTerm || undefined }, 
        });
        setDiseases(response.data);
      } catch (err) {
        setError(
          "Failed to fetch disease library. Please ensure the server is running."
        );
        console.error(err);
      } finally {
        setIsLoading(false);
      }
    };

    // This "debounces" the search input to avoid making an API call on every keystroke
    const debounceTimer = setTimeout(() => {
      fetchDiseases();
    }, 300); // 300ms delay

    // Cleanup function to clear the timer if the component unmounts or search term changes
    return () => clearTimeout(debounceTimer);
  }, [searchTerm]); // Re-run the effect whenever the search term changes

  // Handlers for opening and closing the modal
  const handleDiseaseClick = (disease) => setSelectedDisease(disease);
  const closeModal = () => setSelectedDisease(null);

  return (
    <div className="min-h-screen py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Disease Library
          </h1>
          <p className="text-xl text-gray-600">
            Search our database for detailed plant disease information.
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6 mb-8 border border-gray-200">
          <div className="relative">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-400 w-5 h-5" />
            <input
              type="text"
              placeholder="Search by disease or plant name..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-12 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500"
            />
          </div>
        </div>

        {isLoading && <p className="text-center">Loading library...</p>}
        {error && <p className="text-center text-red-500">{error}</p>}

        {!isLoading && !error && (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {diseases.map((disease) => (
              <DiseaseCard
                key={disease.id}
                disease={disease}
                onClick={handleDiseaseClick}
              />
            ))}
          </div>
        )}

        {/* The Information Modal */}
        {selectedDisease && (
          <div
            className="fixed inset-0 bg-black bg-opacity-60 flex items-center justify-center p-4 z-50"
            onClick={closeModal}
          >
            <div
              className="bg-white rounded-xl max-w-2xl w-full max-h-[90vh] overflow-y-auto"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="p-6">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h2 className="text-2xl font-bold text-gray-900">
                      {selectedDisease.disease_name}
                    </h2>
                    <p className="text-emerald-600 font-medium">
                      {selectedDisease.plant_name}
                    </p>
                  </div>
                  <button
                    onClick={closeModal}
                    className="p-2 hover:bg-gray-100 rounded-full"
                  >
                    <X />
                  </button>
                </div>

                {selectedDisease.image_url && (
                  <div className="mb-6">
                    <img
                      src={`${apiUrl}/images/${selectedDisease.image_url}`}
                      alt={`Image of ${selectedDisease.disease_name}`}
                      className="w-full h-64 object-cover rounded-lg"
                    />
                  </div>
                )}

                <p className="text-gray-600 mb-6">
                  {selectedDisease.description}
                </p>
                <div className="space-y-4">
                  <DetailSection
                    icon={<AlertTriangle className="text-red-500" />}
                    title="Symptoms"
                    items={selectedDisease.symptoms}
                    color="red"
                  />
                  <DetailSection
                    icon={<FlaskConical className="text-yellow-500" />}
                    title="Chemical Treatments"
                    items={selectedDisease.chemical_treatments}
                    color="yellow"
                  />
                  <DetailSection
                    icon={<Shield className="text-blue-500" />}
                    title="Prevention"
                    items={selectedDisease.prevention}
                    color="blue"
                  />
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

const DetailSection = ({ icon, title, items, color }) => (
  <div
    className={`bg-${color}-50 rounded-lg p-4 border-l-4 border-${color}-500`}
  >
    <h3
      className={`font-semibold text-${color}-900 mb-2 flex items-center space-x-2`}
    >
      {icon}
      <span>{title}</span>
    </h3>
    <ul className="space-y-1 text-sm text-gray-700 list-disc list-inside">
      {items.map((item, index) => (
        <li key={index}>{item}</li>
      ))}
    </ul>
  </div>
);

export default DiseaseLibrary;
