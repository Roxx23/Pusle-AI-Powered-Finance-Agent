import React, { useState, useEffect } from 'react';
import { Catalyst } from '../catalyst-types';
import { catalystApi } from '../services/riskCatalystApi';
import CatalystCard from './CatalystCard';

interface CatalystsTabProps {
  portfolioId: number;
}

const CatalystsTab: React.FC<CatalystsTabProps> = ({ portfolioId }) => {
  const [catalysts, setCatalysts] = useState<Catalyst[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadCatalysts();
  }, [portfolioId]);

  const loadCatalysts = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await catalystApi.listCatalysts(portfolioId);
      setCatalysts(data);
    } catch (err: any) {
      console.error('Error loading catalysts:', err);
      setError(err.message || 'Failed to load catalysts');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (catalystId: number) => {
    if (!confirm('Are you sure you want to delete this catalyst?')) {
      return;
    }

    try {
      await catalystApi.deleteCatalyst(catalystId);
      loadCatalysts(); // Reload to show updated list
    } catch (err: any) {
      console.error('Error deleting catalyst:', err);
      alert('Failed to delete catalyst: ' + err.message);
    }
  };

  const upcomingCount = catalysts.filter(c => 
    c.event_date && new Date(c.event_date) > new Date()
  ).length;

  return (
    <div>
      <div style={{ marginBottom: '20px' }}>
        <h3 style={{ margin: '0 0 8px 0', fontSize: '20px', fontWeight: 'bold' }}>Portfolio Catalysts</h3>
        <p style={{ margin: 0, color: '#6b7280', fontSize: '14px' }}>
          {catalysts.length} catalyst{catalysts.length !== 1 ? 's' : ''}
          {upcomingCount > 0 && ` · ${upcomingCount} upcoming`}
        </p>
      </div>

      {loading && (
        <div style={{ textAlign: 'center', padding: '40px', color: '#6b7280' }}>
          Loading catalysts...
        </div>
      )}

      {error && (
        <div style={{
          padding: '16px',
          borderRadius: '8px',
          backgroundColor: '#fef2f2',
          color: '#dc2626',
          marginBottom: '20px'
        }}>
          {error}
        </div>
      )}

      {!loading && !error && catalysts.length === 0 && (
        <div style={{
          textAlign: 'center',
          padding: '40px',
          backgroundColor: '#f9fafb',
          borderRadius: '8px',
          color: '#6b7280'
        }}>
          <p style={{ fontSize: '16px', margin: '0 0 8px 0' }}>📅 No catalysts detected</p>
          <p style={{ fontSize: '14px', margin: 0 }}>
            Scan your holdings to identify upcoming catalysts
          </p>
        </div>
      )}

      {!loading && !error && catalysts.length > 0 && (
        <div>
          {catalysts.map(catalyst => (
            <CatalystCard
              key={catalyst.id}
              catalyst={catalyst}
              onDelete={handleDelete}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default CatalystsTab;
