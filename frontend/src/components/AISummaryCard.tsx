import { AISummary } from '../types';
import { Sparkles, TrendingUp, AlertTriangle } from 'lucide-react';

interface AISummaryCardProps {
  summary: AISummary;
  symbol?: string;
}

export default function AISummaryCard({ summary, symbol }: AISummaryCardProps) {
  const getSentimentColor = (sentiment: string) => {
    switch (sentiment.toLowerCase()) {
      case 'bullish':
        return 'text-green-400 bg-green-400/10 border-green-400/30';
      case 'bearish':
        return 'text-red-400 bg-red-400/10 border-red-400/30';
      default:
        return 'text-yellow-400 bg-yellow-400/10 border-yellow-400/30';
    }
  };

  return (
    <div className="bg-gradient-to-br from-slate-800 to-slate-900 border border-slate-700 rounded-lg p-6">
      <div className="flex items-center gap-2 mb-4">
        <Sparkles className="w-5 h-5 text-primary" />
        <h3 className="text-xl font-bold text-white">
          AI Analysis{symbol ? ` for ${symbol}` : ''}
        </h3>
        <span className={`ml-auto px-3 py-1 rounded-full text-sm font-semibold border ${getSentimentColor(summary.sentiment)}`}>
          {summary.sentiment}
        </span>
      </div>

      <p className="text-gray-300 mb-4 leading-relaxed">{summary.summary}</p>

      {summary.key_points && summary.key_points.length > 0 && (
        <div className="mb-4">
          <h4 className="text-white font-semibold mb-2">Key Points</h4>
          <ul className="space-y-2">
            {summary.key_points.map((point, index) => (
              <li key={index} className="flex items-start gap-2 text-gray-300">
                <span className="text-primary mt-1">•</span>
                <span>{point}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="grid md:grid-cols-2 gap-4 mt-4">
        {summary.opportunities && summary.opportunities.length > 0 && (
          <div className="bg-green-400/5 border border-green-400/20 rounded-lg p-4">
            <div className="flex items-center gap-2 mb-2">
              <TrendingUp className="w-4 h-4 text-green-400" />
              <h4 className="text-green-400 font-semibold text-sm">Opportunities</h4>
            </div>
            <ul className="space-y-1">
              {summary.opportunities.map((opp, index) => (
                <li key={index} className="text-gray-300 text-sm">• {opp}</li>
              ))}
            </ul>
          </div>
        )}

        {summary.risks && summary.risks.length > 0 && (
          <div className="bg-red-400/5 border border-red-400/20 rounded-lg p-4">
            <div className="flex items-center gap-2 mb-2">
              <AlertTriangle className="w-4 h-4 text-red-400" />
              <h4 className="text-red-400 font-semibold text-sm">Risks</h4>
            </div>
            <ul className="space-y-1">
              {summary.risks.map((risk, index) => (
                <li key={index} className="text-gray-300 text-sm">• {risk}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}
