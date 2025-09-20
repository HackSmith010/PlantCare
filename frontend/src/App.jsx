import React, { useState } from 'react';
import Header from './components/Header';
import Footer from './components/Footer';
import LandingPage from './pages/LandingPage';
import DetectionPage from './pages/DetectionPage';
import DiseaseLibrary from './pages/DiseaseLibrary';
import AboutPage from './pages/AboutPage';

function App() {
  const [currentPage, setCurrentPage] = useState('home');

  const renderPage = () => {
    switch(currentPage) {
      case 'home':
        return <LandingPage onNavigate={setCurrentPage} />;
      case 'detect':
        return <DetectionPage onNavigate={setCurrentPage} />;
      case 'library':
        return <DiseaseLibrary onNavigate={setCurrentPage} />;
      case 'about':
        return <AboutPage onNavigate={setCurrentPage} />;
      default:
        return <LandingPage onNavigate={setCurrentPage} />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 to-yellow-50">
      <Header currentPage={currentPage} onNavigate={setCurrentPage} />
      <main className="min-h-screen">
        {renderPage()}
      </main>
      <Footer />
    </div>
  );
}

export default App;