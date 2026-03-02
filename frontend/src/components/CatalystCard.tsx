import React from 'react';
import { Catalyst } from '../catalyst-types';
import CatalystTypeBadge from './CatalystTypeBadge';

interface CatalystCardProps {
  catalyst: Catalyst;
  onDelete?: (catalystId: number) => void;
}

const CatalystCard: React.FC<CatalystCardProps> = ({ catalyst, onDelete }) => {
  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });
  };

  const isUpcoming = catalyst.event_date && new Date(catalyst.event_date) > new Date();

  return (
    <div
      style={{
        border: '1px solid #e5e7eb',
        borderRadius: '8px',
        padding: '16px',
        backgroundColor: 'white',
        marginBottom: '12px',
        borderLeft: isUpcoming ? '4px solid #3b82f6' : undefined
      }}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '12px' }}>
        <div style={{ display: 'flex', gap: '8px', alignItems: 'center', flexWrap: 'wrap' }}>
          <CatalystTypeBadge type={catalyst.type} />
          <span style={{ color: '#6b7280', fontSize: '14px', fontWeight: '500' }}>
            {catalyst.symbol}
          </span>
          {catalyst.event_date && (
            <span
              style={{
                padding: '4px 8px',
                borderRadius: '4px',
                backgroundColor: isUpcoming ? '#dbeafe' : '#f3f4f6',
                color: isUpcoming ? '#1e40af' : '#6b7280',
                fontSize: '12px',
                fontWeight: '500'
              }}
            >
              📅 {formatDate(catalyst.event_date)}
            </span>
          )}
        </div>

        {onDelete && (
          <button
            onClick={() => onDelete(catalyst.id)}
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
            Delete
          </button>
        )}
      </div>

      <p style={{ color: '#374151', fontSize: '14px', lineHeight: '1.5', margin: '0 0 8px 0' }}>
        {catalyst.description}
      </p>

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <span style={{ color: '#9ca3af', fontSize: '12px' }}>
          Detected {formatDate(catalyst.detected_at)}
        </span>
        {isUpcoming && (
          <span style={{ color: '#3b82f6', fontSize: '12px', fontWeight: '500' }}>
            ⏰ Upcoming
          </span>
        )}
      </div>
    </div>
  );
};

export default CatalystCard;
