import { StockQuote } from '../types';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface StockCardProps {
  quote: StockQuote;
}

export default function StockCard({ quote }: StockCardProps) {
  const isPositive = quote.change >= 0;
  const changeColor = isPositive ? 'text-green-400' : 'text-red-400';
  const Icon = isPositive ? TrendingUp : TrendingDown;

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(value);
  };

  const formatLargeNumber = (value?: number) => {
    if (!value) return 'N/A';
    if (value >= 1e12) return `$${(value / 1e12).toFixed(2)}T`;
    if (value >= 1e9) return `$${(value / 1e9).toFixed(2)}B`;
    if (value >= 1e6) return `$${(value / 1e6).toFixed(2)}M`;
    return formatCurrency(value);
  };

  return (
    <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h2 className="text-3xl font-bold text-white">{quote.symbol}</h2>
          <p className="text-gray-400 mt-1">{quote.name}</p>
        </div>
        <div className="text-right">
          <div className="text-3xl font-bold text-white">{formatCurrency(quote.price)}</div>
          <div className={`flex items-center justify-end gap-1 mt-1 ${changeColor}`}>
            <Icon className="w-4 h-4" />
            <span className="font-semibold">
              {isPositive ? '+' : ''}{quote.change.toFixed(2)} ({isPositive ? '+' : ''}{quote.change_percent.toFixed(2)}%)
            </span>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">
        <div>
          <p className="text-gray-400 text-sm">Market Cap</p>
          <p className="text-white font-semibold">{formatLargeNumber(quote.market_cap)}</p>
        </div>
        <div>
          <p className="text-gray-400 text-sm">P/E Ratio</p>
          <p className="text-white font-semibold">{quote.pe_ratio?.toFixed(2) || 'N/A'}</p>
        </div>
        <div>
          <p className="text-gray-400 text-sm">Volume</p>
          <p className="text-white font-semibold">{quote.volume?.toLocaleString() || 'N/A'}</p>
        </div>
        <div>
          <p className="text-gray-400 text-sm">Div Yield</p>
          <p className="text-white font-semibold">
            {quote.dividend_yield ? `${(quote.dividend_yield * 100).toFixed(2)}%` : 'N/A'}
          </p>
        </div>
      </div>

      {(quote.fifty_two_week_high || quote.fifty_two_week_low) && (
        <div className="mt-4 pt-4 border-t border-slate-700">
          <p className="text-gray-400 text-sm mb-2">52 Week Range</p>
          <div className="flex justify-between text-sm">
            <span className="text-white">{formatCurrency(quote.fifty_two_week_low || 0)}</span>
            <span className="text-white">{formatCurrency(quote.fifty_two_week_high || 0)}</span>
          </div>
        </div>
      )}
    </div>
  );
}
