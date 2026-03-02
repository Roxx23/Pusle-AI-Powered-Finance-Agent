import React from 'react';
import { CatalystType } from '../catalyst-types';

interface CatalystTypeBadgeProps {
  type: CatalystType;
}

const CatalystTypeBadge: React.FC<CatalystTypeBadgeProps> = ({ type }) => {
  const getStyle = () => {
    switch (type) {
      case 'earnings':
        return { bg: '#3b82f6', emoji: '📊', label: 'Earnings' };
      case 'product_launch':
        return { bg: '#8b5cf6', emoji: '🚀', label: 'Product Launch' };
      case 'acquisition':
        return { bg: '#ec4899', emoji: '🤝', label: 'Acquisition' };
      case 'regulatory_approval':
        return { bg: '#10b981', emoji: '✅', label: 'Regulatory Approval' };
      case 'partnership':
        return { bg: '#f59e0b', emoji: '🤜🤛', label: 'Partnership' };
    }
  };

  const style = getStyle();

  return (
    <span
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: '4px',
        padding: '4px 10px',
        borderRadius: '4px',
        backgroundColor: style.bg,
        color: 'white',
        fontSize: '12px',
        fontWeight: '500',
      }}
    >
      <span>{style.emoji}</span>
      <span>{style.label}</span>
    </span>
  );
};

export default CatalystTypeBadge;
