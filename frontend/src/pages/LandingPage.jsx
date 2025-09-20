import React from "react";
import {
  ArrowRight,
  Upload,
  BookOpen,
  Shield,
  Zap,
  Users,
  Award,
} from "lucide-react";

const LandingPage = ({ onNavigate }) => {
  const features = [
    {
      icon: <Zap className="w-8 h-8 text-yellow-500" />,
      title: "Instant Detection",
      description: "AI-powered disease detection in seconds with 95%+ accuracy",
    },
    {
      icon: <BookOpen className="w-8 h-8 text-emerald-500" />,
      title: "Comprehensive Library",
      description: "Access detailed information on 100+ plant diseases",
    },
    {
      icon: <Shield className="w-8 h-8 text-blue-500" />,
      title: "Prevention Tips",
      description:
        "Get expert advice on preventing diseases before they spread",
    },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-br from-emerald-600 via-emerald-500 to-yellow-500 opacity-90"></div>
        <div
          className="absolute inset-0"
          style={{
            backgroundImage:
              'url("https://images.pexels.com/photos/1353938/pexels-photo-1353938.jpeg?auto=compress&cs=tinysrgb&w=1920&h=1080")',
            backgroundSize: "cover",
            backgroundPosition: "center",
          }}
        ></div>

        <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 lg:py-32">
          <div className="text-center">
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-green-900 mb-6 leading-tight">
              Detect Plant Diseases
              <span className="block text-yellow-800">Instantly with AI</span>
            </h1>
            <p className="text-xl text-emerald-600 mb-8 max-w-3xl mx-auto leading-relaxed">
              Protect your crops and gardens with advanced machine learning.
              Upload a photo and get instant diagnosis with treatment
              recommendations.
            </p>

            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
              <button
                onClick={() => onNavigate("detect")}
                className="bg-white text-emerald-600 px-8 py-4 rounded-xl font-semibold hover:bg-emerald-50 transition-all duration-300 shadow-lg hover:shadow-xl flex items-center space-x-2 group"
              >
                <Upload className="w-5 h-5 group-hover:scale-110 transition-transform" />
                <span>Upload Image</span>
                <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
              </button>

              <button
                onClick={() => onNavigate("about")}
                className="bg-transparent border-2 border-white text-green px-8 py-4 rounded-xl font-semibold hover:bg-white hover:text-emerald-600 transition-all duration-300"
              >
                Learn More
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-gradient-to-br from-emerald-50 to-yellow-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
              Why Choose PlantCare?
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Advanced AI technology meets agricultural expertise to provide the
              most accurate plant disease detection available.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="bg-white rounded-xl shadow-lg p-8 hover:shadow-xl transition-all duration-300 border border-emerald-100 group"
              >
                <div className="w-16 h-16 bg-gradient-to-br from-emerald-100 to-yellow-100 rounded-xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform duration-300">
                  {feature.icon}
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-4">
                  {feature.title}
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  {feature.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
              How It Works
            </h2>
            <p className="text-xl text-gray-600">
              Simple, fast, and accurate plant disease detection in three steps
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-12 items-center">
            <div className="text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-emerald-500 to-emerald-600 rounded-full flex items-center justify-center mx-auto mb-6">
                <Upload className="w-10 h-10 text-white" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-3">
                1. Upload Image
              </h3>
              <p className="text-gray-600">
                Take or upload a photo of the affected plant leaf or area
              </p>
            </div>

            <div className="text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-yellow-500 to-yellow-600 rounded-full flex items-center justify-center mx-auto mb-6">
                <Zap className="w-10 h-10 text-white" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-3">
                2. AI Analysis
              </h3>
              <p className="text-gray-600">
                Our advanced ML model analyzes the image for disease patterns
              </p>
            </div>

            <div className="text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-blue-500 to-blue-600 rounded-full flex items-center justify-center mx-auto mb-6">
                <Award className="w-10 h-10 text-white" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-3">
                3. Get Results
              </h3>
              <p className="text-gray-600">
                Receive instant diagnosis with treatment recommendations
              </p>
            </div>
          </div>
        </div>
      </section>

    </div>
  );
};

export default LandingPage;
