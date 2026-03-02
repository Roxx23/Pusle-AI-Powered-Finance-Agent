import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft, Plus, TrendingUp, TrendingDown, DollarSign, PieChart, FileText, BarChart3, AlertTriangle, Calendar } from 'lucide-react';
import { portfolioApi } from '../services/portfolioApi';
import { PortfolioDetail, TransactionCreate } from '../portfolio-types';
import HoldingCard from '../components/HoldingCard';
import TransactionList from '../components/TransactionList';
import AddTransactionModal from '../components/AddTransactionModal';
import ThesesTab from '../components/ThesesTab';
import RisksTab from '../components/RisksTab';
import CatalystsTab from '../components/CatalystsTab';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';

export default function PortfolioPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [portfolio, setPortfolio] = useState<PortfolioDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showAddModal, setShowAddModal] = useState(false);
  const [activeTab, setActiveTab] = useState<'holdings' | 'theses' | 'risks' | 'catalysts'>('holdings');

  useEffect(() => {
    if (id) {
      loadPortfolio(parseInt(id));
    }
  }, [id]);

  const loadPortfolio = async (portfolioId: number) => {
    setLoading(true);
    setError(null);

    try {
      const data = await portfolioApi.getPortfolio(portfolioId);
      setPortfolio(data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to load portfolio');
    } finally {
      setLoading(false);
    }
  };

  const handleAddTransaction = async (transaction: TransactionCreate) => {
    if (!id) return;
    await portfolioApi.addTransaction(parseInt(id), transaction);
    await loadPortfolio(parseInt(id));
  };

  const formatCurrency = (value: number | null) => {
    if (value === null) return '$0.00';
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(value);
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

  if (error || !portfolio) {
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
          <ErrorMessage message={error || 'Portfolio not found'} />
        </div>
      </div>
    );
  }

  const isPositive = (portfolio.total_gain_loss || 0) >= 0;
  const gainLossColor = isPositive ? 'text-green-400' : 'text-red-400';
  const Icon = isPositive ? TrendingUp : TrendingDown;

  return (
    <div className="min-h-screen bg-slate-900">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={() => navigate('/')}
            className="flex items-center gap-2 text-gray-400 hover:text-white mb-4"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Home
          </button>

          <div className="flex justify-between items-start">
            <div>
              <h1 className="text-4xl font-bold text-white mb-2">{portfolio.name}</h1>
              <p className="text-gray-400">{portfolio.holdings.length} holdings</p>
            </div>
            <button
              onClick={() => setShowAddModal(true)}
              className="flex items-center gap-2 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
            >
              <Plus className="w-5 h-5" />
              Add Transaction
            </button>
          </div>
        </div>

        {/* Summary Cards */}
        <div className="grid md:grid-cols-4 gap-4 mb-8">
          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
            <div className="flex items-center gap-2 mb-2">
              <DollarSign className="w-5 h-5 text-primary" />
              <span className="text-gray-400">Total Value</span>
            </div>
            <p className="text-2xl font-bold text-white">{formatCurrency(portfolio.total_value)}</p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
            <div className="flex items-center gap-2 mb-2">
              <PieChart className="w-5 h-5 text-primary" />
              <span className="text-gray-400">Total Cost</span>
            </div>
            <p className="text-2xl font-bold text-white">{formatCurrency(portfolio.total_cost)}</p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
            <div className="flex items-center gap-2 mb-2">
              <Icon className={`w-5 h-5 ${gainLossColor}`} />
              <span className="text-gray-400">Gain/Loss</span>
            </div>
            <p className={`text-2xl font-bold ${gainLossColor}`}>
              {formatCurrency(portfolio.total_gain_loss)}
            </p>
          </div>

          <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
            <div className="flex items-center gap-2 mb-2">
              <TrendingUp className={`w-5 h-5 ${gainLossColor}`} />
              <span className="text-gray-400">Return</span>
            </div>
            <p className={`text-2xl font-bold ${gainLossColor}`}>
              {isPositive ? '+' : ''}
              {portfolio.total_gain_loss_percent?.toFixed(2)}%
            </p>
          </div>
        </div>

        {/* Tabs */}
        <div className="mb-8">
          <div className="flex gap-4 border-b border-slate-700">
            <button
              onClick={() => setActiveTab('holdings')}
              className={`flex items-center gap-2 px-4 py-3 border-b-2 transition-colors ${
                activeTab === 'holdings'
                  ? 'border-primary text-white'
                  : 'border-transparent text-gray-400 hover:text-white'
              }`}
            >
              <BarChart3 className="w-4 h-4" />
              Holdings & Transactions
            </button>
            <button
              onClick={() => setActiveTab('theses')}
              className={`flex items-center gap-2 px-4 py-3 border-b-2 transition-colors ${
                activeTab === 'theses'
                  ? 'border-primary text-white'
                  : 'border-transparent text-gray-400 hover:text-white'
              }`}
            >
              <FileText className="w-4 h-4" />
              Investment Theses
            </button>
            <button
              onClick={() => setActiveTab('risks')}
              className={`flex items-center gap-2 px-4 py-3 border-b-2 transition-colors ${
                activeTab === 'risks'
                  ? 'border-primary text-white'
                  : 'border-transparent text-gray-400 hover:text-white'
              }`}
            >
              <AlertTriangle className="w-4 h-4" />
              Risks
            </button>
            <button
              onClick={() => setActiveTab('catalysts')}
              className={`flex items-center gap-2 px-4 py-3 border-b-2 transition-colors ${
                activeTab === 'catalysts'
                  ? 'border-primary text-white'
                  : 'border-transparent text-gray-400 hover:text-white'
              }`}
            >
              <Calendar className="w-4 h-4" />
              Catalysts
            </button>
          </div>
        </div>

        {/* Tab Content */}
        {activeTab === 'holdings' ? (
          <>
            {/* Holdings */}
            <div className="mb-8">
              <h2 className="text-2xl font-bold text-white mb-4">Holdings</h2>
              {portfolio.holdings.length === 0 ? (
                <div className="bg-slate-800 border border-slate-700 rounded-lg p-8 text-center">
                  <p className="text-gray-400 mb-4">No holdings yet</p>
                  <button
                    onClick={() => setShowAddModal(true)}
                    className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
                  >
                    Add Your First Transaction
                  </button>
                </div>
              ) : (
                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {portfolio.holdings.map((holding) => (
                    <HoldingCard
                      key={holding.id}
                      holding={holding}
                      onClick={() => navigate(`/stock/${holding.symbol}`)}
                />
              ))}
            </div>
          )}
        </div>

        {/* Recent Transactions */}
        <div>
          <h2 className="text-2xl font-bold text-white mb-4">Recent Transactions</h2>
          <TransactionList transactions={portfolio.recent_transactions} />
        </div>
      </>
        ) : activeTab === 'theses' ? (
          <ThesesTab portfolioId={parseInt(id!)} />
        ) : activeTab === 'risks' ? (
          <RisksTab portfolioId={parseInt(id!)} />
        ) : (
          <CatalystsTab portfolioId={parseInt(id!)} />
        )}

        {/* Add Transaction Modal */}
        <AddTransactionModal
          isOpen={showAddModal}
          onClose={() => setShowAddModal(false)}
          onSubmit={handleAddTransaction}
        />
      </div>
    </div>
  );
}
