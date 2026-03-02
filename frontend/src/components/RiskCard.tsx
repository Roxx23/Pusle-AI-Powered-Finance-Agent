import React from 'react';
import { Risk } from '../risk-types';
import RiskSeverityBadge from './RiskSeverityBadge';

interface RiskCardProps {
  risk: Risk;
  onResolve?: (riskId: number) => void;
}

const RiskCard: React.FC<RiskCardProps> = ({ risk, onResolve }) => {
  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });
  };

  const getCategoryColor = (category: string) => {
    const colors: Record<string, string> = {
      regulatory: '#3b82f6',
      competitive: '#8b5cf6',
      macro: '#f59e0b',
      operational: '#ec4899',
      financial: '#14b8a6'
    };
    return colors[category] || '#6b7280';
  };

  return (
    <div
      style={{
        border: '1px solid #e5e7eb',
        borderRadius: '8px',
        padding: '16px',
        backgroundColor: 'white',
        marginBottom: '12px'
      }}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '12px' }}>
        <div style={{ display: 'flex', gap: '8px', alignItems: 'center', flexWrap: 'wrap' }}>
          <RiskSeverityBadge severity={risk.severity} />
          <span
            style={{
              padding: '4px 8px',
              borderRadius: '4px',
              backgroundColor: getCategoryColor(risk.category),
              color: 'white',
              fontSize: '12px',
              fontWeight: '500',
              textTransform: 'uppercase'
            }}
          >
            {risk.category}
          </span>
          <span style={{ color: '#6b7280', fontSize: '14px', fontWeight: '500' }}>
            {risk.symbol}
          </span>
        </div>

        {!risk.resolved && onResolve && (
          <button
            onClick={() => onResolve(risk.id)}
            style={{
              padding: '4px 12px',
              borderRadius: '4px',
              border: '1px solid #d1d5db',
              backgroundColor: 'white',
              color: '#6b7280',
              fontSize: '12px',
              cursor: 'pointer'
            }}
          >
            Mark Resolved
          </button>
        )}
      </div>

      <p style={{ color: '#374151', fontSize: '14px', lineHeight: '1.5', margin: '0 0 8px 0' }}>
        {risk.description}
      </p>

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <span style={{ color: '#9ca3af', fontSize: '12px' }}>
          Detected {formatDate(risk.detected_at)}
        </span>
        {risk.resolved && risk.resolved_at && (
          <span style={{ color: '#16a34a', fontSize: '12px', fontWeight: '500' }}>
            ✓ Resolved {formatDate(risk.resolved_at)}
          </span>
        )}
      </div>
    </div>
  );
};

export default RiskCard;
