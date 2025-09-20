import React from "react";
import { ArrowRight } from "lucide-react";

const apiUrl = import.meta.env.VITE_API_BASE_URL
const DiseaseCard = ({ disease, onClick }) => {
  return (
    <div
      onClick={() => onClick(disease)}
      className="bg-white rounded-xl shadow-md hover:shadow-lg transition-all duration-300 overflow-hidden cursor-pointer group border border-gray-200 hover:border-emerald-500"
    >
      <div className="relative h-48 overflow-hidden">
        {disease.image_url ? (
          <img
            src={`${apiUrl}/images/${disease.image_url}`}
            alt={`Image of ${disease.disease_name}`}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
          />
        ) : (
          <div className="w-full h-full bg-gray-100 flex items-center justify-center">
            <span className="text-gray-400 text-sm">No Image</span>
          </div>
        )}
      </div>

      {/* Text Content Section */}
      <div className="p-5">
        <h3 className="font-bold text-lg text-gray-900 group-hover:text-emerald-600 transition-colors">
          {disease.disease_name}
        </h3>
        <p className="text-sm text-gray-600 mb-3">{disease.plant_name}</p>

        <p className="text-sm text-gray-500 line-clamp-3 mb-4">
          {disease.description}
        </p>

        <div className="flex justify-end mt-2">
          <span className="text-emerald-600 text-sm font-semibold flex items-center space-x-1 group-hover:underline">
            <span>More Info</span>
            <ArrowRight className="w-4 h-4" />
          </span>
        </div>
      </div>
    </div>
  );
};

export default DiseaseCard;
