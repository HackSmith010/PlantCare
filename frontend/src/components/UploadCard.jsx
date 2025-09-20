import React, { useState } from 'react';
import { Upload, Camera, Image as ImageIcon, X } from 'lucide-react';

const UploadCard = ({ onImageUpload, uploadedImage, onRemoveImage }) => {
  const [isDragging, setIsDragging] = useState(false);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    
    const files = Array.from(e.dataTransfer.files);
    const imageFile = files.find(file => file.type.startsWith('image/'));
    
    if (imageFile) {
      onImageUpload(imageFile);
    }
  };

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file && file.type.startsWith('image/')) {
      onImageUpload(file);
    }
  };

  const handleWebcam = () => {
    // Webcam functionality would be implemented here
    alert('Webcam feature coming soon!');
  };

  if (uploadedImage) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-6 border border-emerald-100">
        <div className="relative">
          <img
            src={uploadedImage}
            alt="Uploaded plant"
            className="w-full h-64 object-cover rounded-lg"
          />
          <button
            onClick={onRemoveImage}
            className="absolute top-2 right-2 bg-red-500 text-white p-2 rounded-full hover:bg-red-600 transition-colors shadow-lg"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
        <div className="mt-4 text-center">
          <p className="text-emerald-700 font-medium">Image uploaded successfully!</p>
          <p className="text-gray-500 text-sm">Click "Analyze" to detect diseases</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-emerald-100">
      <div
        className={`border-2 border-dashed rounded-xl p-8 text-center transition-all duration-300 ${
          isDragging 
            ? 'border-emerald-500 bg-emerald-50' 
            : 'border-emerald-200 hover:border-emerald-300 hover:bg-emerald-25'
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <div className="flex flex-col items-center space-y-4">
          <div className="w-16 h-16 bg-gradient-to-br from-emerald-500 to-emerald-600 rounded-full flex items-center justify-center">
            <ImageIcon className="w-8 h-8 text-white" />
          </div>
          
          <div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              Upload Plant Image
            </h3>
            <p className="text-gray-500 mb-4">
              Drag and drop an image here, or click to select
            </p>
          </div>

          <div className="flex flex-col sm:flex-row gap-3 w-full max-w-sm">
            <label className="flex-1">
              <input
                type="file"
                accept="image/*"
                onChange={handleFileSelect}
                className="hidden"
              />
              <div className="bg-emerald-600 text-white px-4 py-2 rounded-lg hover:bg-emerald-700 transition-colors cursor-pointer flex items-center justify-center space-x-2">
                <Upload className="w-4 h-4" />
                <span>Browse Files</span>
              </div>
            </label>
            
            <button
              onClick={handleWebcam}
              className="flex-1 bg-yellow-500 text-white px-4 py-2 rounded-lg hover:bg-yellow-600 transition-colors flex items-center justify-center space-x-2"
            >
              <Camera className="w-4 h-4" />
              <span>Use Camera</span>
            </button>
          </div>

          <p className="text-xs text-gray-400 mt-2">
            Supports: JPG, PNG, WebP (Max: 5MB)
          </p>
        </div>
      </div>
    </div>
  );
};

export default UploadCard;