import api from './api';
import { Risk } from '../risk-types';
import { Catalyst } from '../catalyst-types';

export interface ScanResult {
  portfolio_id: number;
  risks_detected: number;
  catalysts_detected: number;
  symbols_scanned: string[];
  scanned_at: string;
}

// Risk API
export const riskApi = {
  // List all risks for a portfolio
  listRisks: async (portfolioId: number, includeResolved: boolean = false): Promise<Risk[]> => {
    const response = await api.get(`/portfolio/${portfolioId}/risks`, {
      params: { include_resolved: includeResolved }
    });
    return response.data;
  },

  // Scan for risks for a specific symbol
  scanRisks: async (portfolioId: number, symbol: string): Promise<Risk[]> => {
    const response = await api.post(`/portfolio/${portfolioId}/risks/${symbol}/scan`);
    return response.data;
  },

  // Mark a risk as resolved
  resolveRisk: async (riskId: number): Promise<Risk> => {
    const response = await api.post(`/risks/${riskId}/resolve`);
    return response.data;
  }
};

// Catalyst API
export const catalystApi = {
  // List all catalysts for a portfolio
  listCatalysts: async (portfolioId: number): Promise<Catalyst[]> => {
    const response = await api.get(`/portfolio/${portfolioId}/catalysts`);
    return response.data;
  },

  // Scan for catalysts for a specific symbol
  scanCatalysts: async (portfolioId: number, symbol: string): Promise<Catalyst[]> => {
    const response = await api.post(`/portfolio/${portfolioId}/catalysts/${symbol}/scan`);
    return response.data;
  },

  // Delete a catalyst
  deleteCatalyst: async (catalystId: number): Promise<void> => {
    await api.delete(`/catalysts/${catalystId}`);
  }
};

// Combined scan API
export const scanApi = {
  // Scan a specific symbol for both risks and catalysts
  scanSymbol: async (portfolioId: number, symbol: string): Promise<{ risks: Risk[], catalysts: Catalyst[] }> => {
    const [risks, catalysts] = await Promise.all([
      riskApi.scanRisks(portfolioId, symbol),
      catalystApi.scanCatalysts(portfolioId, symbol)
    ]);
    return { risks, catalysts };
  }
};
