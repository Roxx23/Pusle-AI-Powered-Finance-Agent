import React, { useState, useEffect } from 'react';
import { Risk } from '../risk-types';
import { riskApi } from '../services/riskCatalystApi';
import RiskCard from './RiskCard';

interface RisksTabProps {
  portfolioId: number;
}

const RisksTab: React.FC<RisksTabProps> = ({ portfolioId }) => {
  const [risks, setRisks] = useState<Risk[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [includeResolved, setIncludeResolved] = useState(false);

  useEffect(() => {
    loadRisks();
  }, [portfolioId, includeResolved]);

  const loadRisks = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await riskApi.listRisks(portfolioId, includeResolved);
      setRisks(data);
    } catch (err: any) {
      console.error('Error loading risks:', err);
      setError(err.message || 'Failed to load risks');
    } finally {
      setLoading(false);
    }
  };

  const handleResolve = async (riskId: number) => {
    try {
      await riskApi.resolveRisk(riskId);
      loadRisks(); // Reload to show updated status
    } catch (err: any) {
      console.error('Error resolving risk:', err);
      alert('Failed to resolve risk: ' + err.message);
    }
  };

  const unresolvedCount = risks.filter(r => !r.resolved).length;
  const resolvedCount = risks.filter(r => r.resolved).length;

  return (
    <div>
      <div style={{ marginBottom: '20px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h3 style={{ margin: '0 0 8px 0', fontSize: '20px', fontWeight: 'bold' }}>Portfolio Risks</h3>
          <p style={{ margin: 0, color: '#6b7280', fontSize: '14px' }}>
            {unresolvedCount} active risk{unresolvedCount !== 1 ? 's' : ''}
            {resolvedCount > 0 && `, ${resolvedCount} resolved`}
          </p>
        </div>

        <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer' }}>
          <input
            type="checkbox"
            checked={includeResolved}
            onChange={(e) => setIncludeResolved(e.target.checked)}
            style={{ cursor: 'pointer' }}
          />
          <span style={{ fontSize: '14px', color: '#6b7280' }}>Show resolved</span>
        </label>
      </div>

      {loading && (
        <div style={{ textAlign: 'center', padding: '40px', color: '#6b7280' }}>
          Loading risks...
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

      {!loading && !error && risks.length === 0 && (
        <div style={{
          textAlign: 'center',
          padding: '40px',
          backgroundColor: '#f9fafb',
          borderRadius: '8px',
          color: '#6b7280'
        }}>
          <p style={{ fontSize: '16px', margin: '0 0 8px 0' }}>✨ No risks detected</p>
          <p style={{ fontSize: '14px', margin: 0 }}>
            Scan your holdings to detect potential risks
          </p>
        </div>
      )}

      {!loading && !error && risks.length > 0 && (
        <div>
          {risks.map(risk => (
            <RiskCard
              key={risk.id}
              risk={risk}
              onResolve={handleResolve}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default RisksTab;
