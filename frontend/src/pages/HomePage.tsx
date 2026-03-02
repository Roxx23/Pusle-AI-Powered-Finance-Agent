import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import SearchBar from '../components/SearchBar';
import { TrendingUp, Newspaper, Sparkles, Target, Briefcase } from 'lucide-react';
import { portfolioApi } from '../services/portfolioApi';

export default function HomePage() {
  const navigate = useNavigate();
  const [portfolioId, setPortfolioId] = useState<number | null>(null);

  useEffect(() => {
    loadOrCreatePortfolio();
  }, []);

  const loadOrCreatePortfolio = async () => {
    try {
      console.log('[DEBUG] Fetching portfolios...');
      const portfolios = await portfolioApi.listPortfolios();
      console.log('[DEBUG] Portfolios received:', portfolios);
      
      if (portfolios.length > 0) {
        console.log('[DEBUG] Setting portfolio ID:', portfolios[0].id);
        setPortfolioId(portfolios[0].id);
      } else {
        console.log('[DEBUG] No portfolios found, creating new one...');
        const newPortfolio = await portfolioApi.createPortfolio("My Portfolio");
        console.log('[DEBUG] New portfolio created:', newPortfolio);
        setPortfolioId(newPortfolio.id);
      }
    } catch (error) {
      console.error('[ERROR] Failed to load portfolio:', error);
      console.error('[ERROR] Full error object:', JSON.stringify(error, null, 2));
    }
  };

  const handleSearch = (symbol: string) => {
    navigate(`/stock/${symbol}`);
  };

  const popularStocks = ['AAPL', 'TSLA', 'GOOGL', 'MSFT', 'AMZN', 'NVDA'];

  console.log('[DEBUG] Rendering HomePage, portfolioId:', portfolioId);

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-800">
      <div className="container mx-auto px-4 py-12">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h1 className="text-5xl md:text-6xl font-bold text-white mb-4">
            Pulse<span className="text-primary">.</span>
          </h1>
          <p className="text-xl text-gray-300 mb-8">
            AI-Powered Finance Assistant for Smarter Investing
          </p>
        </div>

        {/* Search Bar */}
        <div className="mb-12">
          <SearchBar onSearch={handleSearch} />
        </div>

        {/* Quick Actions */}
        <div className="flex justify-center gap-4 mb-12">
          {portfolioId ? (
            <button
              onClick={() => {
                console.log('[DEBUG] Button clicked! Navigating to:', `/portfolio/${portfolioId}`);
                navigate(`/portfolio/${portfolioId}`);
              }}
              className="flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors font-semibold"
            >
              <Briefcase className="w-5 h-5" />
              View Portfolio
            </button>
          ) : (
            <div className="text-gray-400 text-sm">
              Loading portfolio...
            </div>
          )}
        </div>

        {/* Popular Stocks */}
        <div className="mb-12">
          <p className="text-center text-gray-400 mb-4">Popular Stocks</p>
          <div className="flex flex-wrap justify-center gap-3">
            {popularStocks.map((symbol) => (
              <button
                key={symbol}
                onClick={() => handleSearch(symbol)}
                className="px-4 py-2 bg-slate-800 border border-slate-700 rounded-lg text-white hover:border-primary hover:text-primary transition-colors"
              >
                {symbol}
              </button>
            ))}
          </div>
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 max-w-6xl mx-auto">
          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6 text-center">
            <TrendingUp className="w-10 h-10 text-primary mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">Real-Time Data</h3>
            <p className="text-gray-400 text-sm">
              Live stock prices, market cap, and key metrics
            </p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6 text-center">
            <Newspaper className="w-10 h-10 text-primary mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">Curated News</h3>
            <p className="text-gray-400 text-sm">
              Latest financial news from trusted sources
            </p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6 text-center">
            <Sparkles className="w-10 h-10 text-primary mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">AI Summaries</h3>
            <p className="text-gray-400 text-sm">
              Plain-English summaries powered by AI
            </p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6 text-center">
            <Target className="w-10 h-10 text-primary mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">Portfolio Tracking</h3>
            <p className="text-gray-400 text-sm">
              Track holdings and calculate real-time P&L
            </p>
          </div>
        </div>

        {/* Footer */}
        <div className="text-center mt-16 text-gray-500 text-sm">
          <p>Free, AI-powered finance assistant for retail investors</p>
          <p className="mt-2 text-xs">Phase 2: Portfolio Tracking ✅</p>
        </div>
      </div>
    </div>
  );
}
