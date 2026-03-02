import React from 'react';
import { RiskSeverity } from '../risk-types';

interface RiskSeverityBadgeProps {
  severity: RiskSeverity;
}

const RiskSeverityBadge: React.FC<RiskSeverityBadgeProps> = ({ severity }) => {
  const getStyle = () => {
    switch (severity) {
      case 'critical':
        return { bg: '#dc2626', emoji: '🔴', label: 'CRITICAL' };
      case 'high':
        return { bg: '#ea580c', emoji: '🟠', label: 'HIGH' };
      case 'medium':
        return { bg: '#ca8a04', emoji: '🟡', label: 'MEDIUM' };
      case 'low':
        return { bg: '#16a34a', emoji: '🟢', label: 'LOW' };
    }
  };

  const style = getStyle();

  return (
    <span
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: '4px',
        padding: '4px 8px',
        borderRadius: '4px',
        backgroundColor: style.bg,
        color: 'white',
        fontSize: '12px',
        fontWeight: 'bold',
      }}
    >
      <span>{style.emoji}</span>
      <span>{style.label}</span>
    </span>
  );
};

export default RiskSeverityBadge;
