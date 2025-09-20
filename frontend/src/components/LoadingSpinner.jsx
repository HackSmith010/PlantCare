import React from 'react';

const LoadingSpinner = ({ message = "Analyzing image..." }) => {
  return (
    <div className="flex flex-col items-center justify-center py-8">
      <div className="relative">
        <div className="w-16 h-16 border-4 border-emerald-200 rounded-full animate-spin">
          <div className="absolute top-0 left-0 w-16 h-16 border-4 border-transparent border-t-emerald-600 rounded-full animate-spin"></div>
        </div>
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-4 h-4 bg-emerald-600 rounded-full animate-pulse"></div>
        </div>
      </div>
      <p className="mt-4 text-emerald-700 font-medium animate-pulse">{message}</p>
    </div>
  );
};

export default LoadingSpinner;