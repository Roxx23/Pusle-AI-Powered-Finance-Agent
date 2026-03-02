import { Holding } from '../portfolio-types';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface HoldingCardProps {
  holding: Holding;
  onClick?: () => void;
}

export default function HoldingCard({ holding, onClick }: HoldingCardProps) {
  const isPositive = (holding.gain_loss || 0) >= 0;
  const gainLossColor = isPositive ? 'text-green-400' : 'text-red-400';
  const bgColor = isPositive ? 'bg-green-400/10' : 'bg-red-400/10';
  const Icon = isPositive ? TrendingUp : TrendingDown;

  const formatCurrency = (value: number | null) => {
    if (value === null) return 'N/A';
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(value);
  };

  return (
    <div
      onClick={onClick}
      className={`bg-slate-800 border border-slate-700 rounded-lg p-4 ${
        onClick ? 'cursor-pointer hover:border-primary transition-colors' : ''
      }`}
    >
      <div className="flex justify-between items-start mb-3">
        <div>
          <h3 className="text-xl font-bold text-white">{holding.symbol}</h3>
          <p className="text-gray-400 text-sm">{holding.shares} shares</p>
        </div>
        <div className="text-right">
          <div className="text-lg font-semibold text-white">
            {formatCurrency(holding.market_value)}
          </div>
          <div className={`flex items-center justify-end gap-1 text-sm ${gainLossColor}`}>
            <Icon className="w-4 h-4" />
            <span>
              {formatCurrency(holding.gain_loss)} ({isPositive ? '+' : ''}
              {holding.gain_loss_percent?.toFixed(2)}%)
            </span>
          </div>
        </div>
      </div>

      <div className={`grid grid-cols-2 gap-2 p-2 rounded ${bgColor}`}>
        <div>
          <p className="text-gray-400 text-xs">Avg Cost</p>
          <p className="text-white text-sm font-semibold">{formatCurrency(holding.average_cost)}</p>
        </div>
        <div>
          <p className="text-gray-400 text-xs">Current</p>
          <p className="text-white text-sm font-semibold">{formatCurrency(holding.current_price)}</p>
        </div>
      </div>
    </div>
  );
}
