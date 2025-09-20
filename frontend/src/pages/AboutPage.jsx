import React from 'react';
import { Brain, Database, Code, Users, Award, Globe } from 'lucide-react';

const AboutPage = ({ onNavigate }) => {
  const techStack = [
    { name: 'React', description: 'Frontend framework', color: 'bg-blue-500' },
    { name: 'TensorFlow', description: 'ML framework', color: 'bg-orange-500' },
    { name: 'FastAPI', description: 'Backend API', color: 'bg-emerald-500' },
    { name: 'Python', description: 'Core language', color: 'bg-yellow-500' },
    { name: 'PostgreSQL', description: 'Database', color: 'bg-blue-600' },
    { name: 'AWS', description: 'Cloud hosting', color: 'bg-gray-700' }
  ];

  const features = [
    {
      icon: <Brain className="w-8 h-8 text-emerald-500" />,
      title: "Advanced AI Model",
      description: "Our deep learning model is trained on over 100,000 plant images with 95%+ accuracy rate."
    },
    {
      icon: <Database className="w-8 h-8 text-blue-500" />,
      title: "PlantVillage Dataset",
      description: "Built using the comprehensive PlantVillage dataset covering 14 crop species and 26 diseases."
    },
    {
      icon: <Globe className="w-8 h-8 text-yellow-500" />,
      title: "Real-time Detection",
      description: "Get instant disease identification and treatment recommendations in seconds."
    }
  ];

  const stats = [
    { number: "100K+", label: "Training Images" },
    { number: "95%+", label: "Accuracy Rate" },
    { number: "26", label: "Disease Types" },
    { number: "14", label: "Crop Species" }
  ];

  return (
    <div className="min-h-screen py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        {/* Hero Section */}
        <div className="text-center mb-16">
          <h1 className="text-4xl lg:text-5xl font-bold text-gray-900 mb-6">
            About PlantCare
          </h1>
          <p className="text-xl text-gray-600 max-w-4xl mx-auto leading-relaxed">
            PlantCare is an advanced AI-powered platform for plant disease detection, 
            helping farmers and gardeners maintain healthy crops through cutting-edge 
            machine learning technology.
          </p>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-8 mb-16">
          {stats.map((stat, index) => (
            <div key={index} className="text-center bg-white rounded-xl shadow-lg p-6 border border-emerald-100">
              <div className="text-3xl lg:text-4xl font-bold text-emerald-600 mb-2">
                {stat.number}
              </div>
              <div className="text-gray-600 font-medium">
                {stat.label}
              </div>
            </div>
          ))}
        </div>

        {/* Features */}
        <section className="mb-16">
          <h2 className="text-3xl font-bold text-gray-900 text-center mb-12">
            Our Technology
          </h2>
          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <div key={index} className="bg-white rounded-xl shadow-lg p-8 text-center border border-emerald-100 hover:shadow-xl transition-shadow">
                <div className="w-16 h-16 bg-gradient-to-br from-emerald-100 to-yellow-100 rounded-xl flex items-center justify-center mx-auto mb-6">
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
        </section>

        {/* Tech Stack */}
        <section className="mb-16">
          <h2 className="text-3xl font-bold text-gray-900 text-center mb-12">
            Technology Stack
          </h2>
          <div className="bg-white rounded-xl shadow-lg p-8 border border-emerald-100">
            <div className="grid md:grid-cols-3 lg:grid-cols-6 gap-6">
              {techStack.map((tech, index) => (
                <div key={index} className="text-center group">
                  <div className={`w-16 h-16 ${tech.color} rounded-xl flex items-center justify-center mx-auto mb-3 group-hover:scale-110 transition-transform`}>
                    <Code className="w-8 h-8 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-900 mb-1">{tech.name}</h3>
                  <p className="text-sm text-gray-600">{tech.description}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Dataset Information */}
        <section className="mb-16">
          <div className="bg-gradient-to-br from-emerald-50 to-yellow-50 rounded-xl p-8 border border-emerald-100">
            <div className="grid lg:grid-cols-2 gap-8 items-center">
              <div>
                <h2 className="text-3xl font-bold text-gray-900 mb-6">
                  PlantVillage Dataset
                </h2>
                <p className="text-gray-700 mb-6 leading-relaxed">
                  Our AI model is built on the renowned PlantVillage dataset, one of the most 
                  comprehensive plant disease datasets available. This dataset contains over 
                  50,000 expert-curated images of healthy and diseased crop leaves.
                </p>
                <div className="space-y-3">
                  <div className="flex items-center space-x-3">
                    <div className="w-2 h-2 bg-emerald-500 rounded-full"></div>
                    <span className="text-gray-700">14 crop species covered</span>
                  </div>
                  <div className="flex items-center space-x-3">
                    <div className="w-2 h-2 bg-emerald-500 rounded-full"></div>
                    <span className="text-gray-700">26 diseases + healthy samples</span>
                  </div>
                  <div className="flex items-center space-x-3">
                    <div className="w-2 h-2 bg-emerald-500 rounded-full"></div>
                    <span className="text-gray-700">50,000+ high-quality images</span>
                  </div>
                  <div className="flex items-center space-x-3">
                    <div className="w-2 h-2 bg-emerald-500 rounded-full"></div>
                    <span className="text-gray-700">Expert-verified annotations</span>
                  </div>
                </div>
              </div>
              <div className="text-center">
                <div className="w-64 h-64 bg-white rounded-xl shadow-lg flex items-center justify-center mx-auto border border-emerald-200">
                  <div className="text-center">
                    <Database className="w-16 h-16 text-emerald-500 mx-auto mb-4" />
                    <h3 className="text-xl font-bold text-gray-900 mb-2">Dataset Stats</h3>
                    <div className="space-y-1 text-sm text-gray-600">
                      <p>50,000+ Images</p>
                      <p>14 Crop Species</p>
                      <p>26 Disease Types</p>
                      <p>95%+ Accuracy</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Mission */}
        <section className="mb-16">
          <div className="text-center">
            <h2 className="text-3xl font-bold text-gray-900 mb-8">Our Mission</h2>
            <div className="max-w-4xl mx-auto">
              <p className="text-xl text-gray-600 leading-relaxed mb-8">
                We believe technology can revolutionize agriculture by making expert plant disease 
                diagnosis accessible to everyone. Our mission is to help farmers and gardeners 
                protect their crops, reduce losses, and promote sustainable farming practices 
                through AI-powered solutions.
              </p>
              <div className="grid md:grid-cols-3 gap-8 mt-12">
                <div className="text-center">
                  <div className="w-16 h-16 bg-emerald-500 rounded-full flex items-center justify-center mx-auto mb-4">
                    <Users className="w-8 h-8 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-900 mb-2">Accessibility</h3>
                  <p className="text-gray-600">Making expert knowledge available to all farmers</p>
                </div>
                <div className="text-center">
                  <div className="w-16 h-16 bg-yellow-500 rounded-full flex items-center justify-center mx-auto mb-4">
                    <Award className="w-8 h-8 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-900 mb-2">Accuracy</h3>
                  <p className="text-gray-600">Delivering reliable, science-based results</p>
                </div>
                <div className="text-center">
                  <div className="w-16 h-16 bg-blue-500 rounded-full flex items-center justify-center mx-auto mb-4">
                    <Globe className="w-8 h-8 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-900 mb-2">Impact</h3>
                  <p className="text-gray-600">Supporting global food security initiatives</p>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* CTA */}
        <div className="bg-emerald-600 rounded-xl p-8 text-center text-white">
          <h2 className="text-3xl font-bold mb-4">Ready to Protect Your Plants?</h2>
          <p className="text-xl text-emerald-100 mb-8 max-w-2xl mx-auto">
            Join thousands of farmers and gardeners using PlantCare to maintain healthy crops.
          </p>
          <button 
            onClick={() => onNavigate('detect')}
            className="bg-white text-emerald-600 px-8 py-4 rounded-xl font-semibold hover:bg-emerald-50 transition-colors shadow-lg hover:shadow-xl"
          >
            Start Detection Now
          </button>
        </div>
      </div>
    </div>
  );
};

export default AboutPage;