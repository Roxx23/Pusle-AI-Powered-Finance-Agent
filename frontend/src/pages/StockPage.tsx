import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft } from 'lucide-react';
import SearchBar from '../components/SearchBar';
import StockCard from '../components/StockCard';
import NewsCard from '../components/NewsCard';
import AISummaryCard from '../components/AISummaryCard';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { stockApi, newsApi, aiApi } from '../services/api';
import { StockData, NewsResponse, AISummary } from '../types';

export default function StockPage() {
  const { symbol } = useParams<{ symbol: string }>();
  const navigate = useNavigate();

  const [stockData, setStockData] = useState<StockData | null>(null);
  const [news, setNews] = useState<NewsResponse | null>(null);
  const [aiSummary, setAiSummary] = useState<AISummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (symbol) {
      loadStockData(symbol);
    }
  }, [symbol]);

  const loadStockData = async (sym: string) => {
    setLoading(true);
    setError(null);

    try {
      // Load all data in parallel
      const [stockResponse, newsResponse, aiResponse] = await Promise.allSettled([
        stockApi.getStock(sym),
        newsApi.getNews(sym, 20),
        aiApi.summarizeNews(sym, 10),
      ]);

      if (stockResponse.status === 'fulfilled') {
        setStockData(stockResponse.value);
      } else {
        throw new Error(`Stock ${sym} not found`);
      }

      if (newsResponse.status === 'fulfilled') {
        setNews(newsResponse.value);
      }

      if (aiResponse.status === 'fulfilled') {
        setAiSummary(aiResponse.value);
      }
    } catch (err: any) {
      setError(err.message || 'Failed to load stock data');
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = (newSymbol: string) => {
    navigate(`/stock/${newSymbol}`);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-900">
        <div className="container mx-auto px-4 py-8">
          <LoadingSpinner />
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-slate-900">
        <div className="container mx-auto px-4 py-8">
          <button
            onClick={() => navigate('/')}
            className="flex items-center gap-2 text-gray-400 hover:text-white mb-6"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Home
          </button>
          <ErrorMessage message={error} />
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-900">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-6">
          <button
            onClick={() => navigate('/')}
            className="flex items-center gap-2 text-gray-400 hover:text-white mb-4"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Home
          </button>
          <SearchBar onSearch={handleSearch} placeholder="Search another stock..." />
        </div>

        {/* Stock Quote */}
        {stockData && (
          <div className="mb-8">
            <StockCard quote={stockData.quote} />
          </div>
        )}

        {/* About */}
        {stockData?.about && (
          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6 mb-8">
            <h3 className="text-xl font-bold text-white mb-3">About</h3>
            <p className="text-gray-300 leading-relaxed">{stockData.about}</p>
            {(stockData.sector || stockData.industry) && (
              <div className="flex gap-4 mt-4">
                {stockData.sector && (
                  <div>
                    <span className="text-gray-400 text-sm">Sector: </span>
                    <span className="text-white">{stockData.sector}</span>
                  </div>
                )}
                {stockData.industry && (
                  <div>
                    <span className="text-gray-400 text-sm">Industry: </span>
                    <span className="text-white">{stockData.industry}</span>
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* AI Summary */}
        {aiSummary && (
          <div className="mb-8">
            <AISummaryCard summary={aiSummary} symbol={symbol} />
          </div>
        )}

        {/* News */}
        {news && news.articles.length > 0 && (
          <div>
            <h3 className="text-2xl font-bold text-white mb-4">Latest News</h3>
            <div className="space-y-4">
              {news.articles.map((article, index) => (
                <NewsCard key={index} article={article} />
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
