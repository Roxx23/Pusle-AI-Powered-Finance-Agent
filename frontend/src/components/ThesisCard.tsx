import { useState } from 'react';
import { FileText, Edit, Trash2, RefreshCw, AlertCircle } from 'lucide-react';
import ThesisHealthIndicator from './ThesisHealthIndicator';
import { Thesis, ThesisHealthCheck } from '../thesis-types';

interface ThesisCardProps {
  thesis: Thesis;
  onEdit: () => void;
  onDelete: () => void;
  onCheckHealth: () => Promise<ThesisHealthCheck>;
}

export default function ThesisCard({ thesis, onEdit, onDelete, onCheckHealth }: ThesisCardProps) {
  const [checking, setChecking] = useState(false);
  const [healthCheck, setHealthCheck] = useState<ThesisHealthCheck | null>(null);
  const [showFullContent, setShowFullContent] = useState(false);

  const handleCheckHealth = async () => {
    setChecking(true);
    try {
      const result = await onCheckHealth();
      setHealthCheck(result);
    } catch (error) {
      console.error('Failed to check health:', error);
      alert('Failed to check thesis health. Please try again.');
    } finally {
      setChecking(false);
    }
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  };

  const contentPreview = thesis.content.length > 200 
    ? thesis.content.substring(0, 200) + '...' 
    : thesis.content;

  return (
    <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center gap-3">
          <div className="bg-primary/10 rounded-full p-2">
            <FileText className="w-5 h-5 text-primary" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">{thesis.symbol} Investment Thesis</h3>
            <div className="text-sm text-gray-400">
              Last updated {formatDate(thesis.updated_at)}
            </div>
          </div>
        </div>
        
        <div className="flex items-center gap-2">
          <button
            onClick={onEdit}
            className="p-2 text-gray-400 hover:text-white hover:bg-slate-700 rounded-lg transition-colors"
            title="Edit thesis"
          >
            <Edit className="w-4 h-4" />
          </button>
          <button
            onClick={onDelete}
            className="p-2 text-gray-400 hover:text-red-500 hover:bg-slate-700 rounded-lg transition-colors"
            title="Delete thesis"
          >
            <Trash2 className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Thesis Content */}
      <div className="mb-4">
        <div className="prose prose-invert prose-sm max-w-none">
          <pre className="whitespace-pre-wrap font-sans text-gray-300 text-sm">
            {showFullContent ? thesis.content : contentPreview}
          </pre>
        </div>
        {thesis.content.length > 200 && (
          <button
            onClick={() => setShowFullContent(!showFullContent)}
            className="text-xs text-primary hover:text-primary/80 mt-2"
          >
            {showFullContent ? 'Show less' : 'Show more'}
          </button>
        )}
      </div>

      {/* Health Status */}
      <div className="border-t border-slate-700 pt-4">
        <div className="flex items-center justify-between mb-3">
          <div className="text-sm text-gray-400">Thesis Health</div>
          <button
            onClick={handleCheckHealth}
            disabled={checking}
            className="flex items-center gap-2 px-3 py-1.5 text-xs bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition-colors disabled:opacity-50"
          >
            <RefreshCw className={`w-3 h-3 ${checking ? 'animate-spin' : ''}`} />
            {checking ? 'Checking...' : 'Check Health'}
          </button>
        </div>

        <div className="space-y-3">
          <ThesisHealthIndicator 
            status={healthCheck?.health_status || thesis.health_status} 
            score={healthCheck?.health_score}
          />

          {thesis.last_checked_at && (
            <div className="text-xs text-gray-500">
              Last checked {formatDate(thesis.last_checked_at)}
            </div>
          )}

          {healthCheck && (
            <div className="space-y-3 mt-4">
              {/* Summary */}
              <div className="bg-slate-900 rounded-lg p-3">
                <div className="text-sm text-gray-300">{healthCheck.summary}</div>
              </div>

              {/* Concerns */}
              {healthCheck.concerns.length > 0 && (
                <div className="bg-red-500/5 border border-red-500/20 rounded-lg p-3">
                  <div className="flex items-center gap-2 mb-2">
                    <AlertCircle className="w-4 h-4 text-red-500" />
                    <div className="text-sm font-medium text-red-400">Concerns</div>
                  </div>
                  <ul className="space-y-1">
                    {healthCheck.concerns.map((concern, i) => (
                      <li key={i} className="text-xs text-red-300">⚠️ {concern}</li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Supporting Evidence */}
              {healthCheck.supporting_evidence.length > 0 && (
                <div className="bg-green-500/5 border border-green-500/20 rounded-lg p-3">
                  <div className="text-sm font-medium text-green-400 mb-2">Supporting Evidence</div>
                  <ul className="space-y-1">
                    {healthCheck.supporting_evidence.map((evidence, i) => (
                      <li key={i} className="text-xs text-green-300">✓ {evidence}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
