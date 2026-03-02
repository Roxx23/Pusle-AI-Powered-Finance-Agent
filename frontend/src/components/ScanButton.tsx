import React, { useState } from 'react';
import { scanApi } from '../services/riskCatalystApi';

interface ScanButtonProps {
  portfolioId: number;
  symbol: string;
  onScanComplete?: () => void;
}

const ScanButton: React.FC<ScanButtonProps> = ({ portfolioId, symbol, onScanComplete }) => {
  const [scanning, setScanning] = useState(false);
  const [result, setResult] = useState<{ risks: number, catalysts: number } | null>(null);

  const handleScan = async () => {
    try {
      setScanning(true);
      setResult(null);
      
      const data = await scanApi.scanSymbol(portfolioId, symbol);
      
      setResult({
        risks: data.risks.length,
        catalysts: data.catalysts.length
      });
      
      if (onScanComplete) {
        onScanComplete();
      }
      
      // Auto-clear result after 3 seconds
      setTimeout(() => setResult(null), 3000);
    } catch (err: any) {
      console.error('Error scanning:', err);
      alert('Failed to scan: ' + err.message);
    } finally {
      setScanning(false);
    }
  };

  return (
    <div style={{ display: 'inline-block' }}>
      <button
        onClick={handleScan}
        disabled={scanning}
        style={{
          padding: '8px 16px',
          borderRadius: '6px',
          border: '1px solid #3b82f6',
          backgroundColor: scanning ? '#1e40af' : '#3b82f6',
          color: 'white',
          fontSize: '14px',
          fontWeight: '500',
          cursor: scanning ? 'wait' : 'pointer',
          display: 'flex',
          alignItems: 'center',
          gap: '8px',
          opacity: scanning ? 0.7 : 1
        }}
      >
        {scanning ? (
          <>
            <span className="animate-spin">🔄</span>
            <span>Scanning {symbol}...</span>
          </>
        ) : result ? (
          <>
            <span>✓</span>
            <span>
              Found {result.risks} risk{result.risks !== 1 ? 's' : ''}, 
              {result.catalysts} catalyst{result.catalysts !== 1 ? 's' : ''}
            </span>
          </>
        ) : (
          <>
            <span>🔍</span>
            <span>Scan {symbol}</span>
          </>
        )}
      </button>
    </div>
  );
};

export default ScanButton;
