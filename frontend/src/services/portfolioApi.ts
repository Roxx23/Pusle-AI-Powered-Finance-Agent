import axios from 'axios';
import { Portfolio, PortfolioDetail, Transaction, TransactionCreate, Holding } from '../portfolio-types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const portfolioApi = {
  // Create portfolio
  createPortfolio: async (name: string = "My Portfolio"): Promise<Portfolio> => {
    const response = await api.post('/portfolio', { name });
    return response.data;
  },

  // List all portfolios
  listPortfolios: async (): Promise<Portfolio[]> => {
    const response = await api.get('/portfolio');
    return response.data;
  },

  // Get portfolio details
  getPortfolio: async (id: number): Promise<PortfolioDetail> => {
    const response = await api.get(`/portfolio/${id}`);
    return response.data;
  },

  // Delete portfolio
  deletePortfolio: async (id: number): Promise<void> => {
    await api.delete(`/portfolio/${id}`);
  },

  // Add transaction
  addTransaction: async (portfolioId: number, transaction: TransactionCreate): Promise<Transaction> => {
    const response = await api.post(`/portfolio/${portfolioId}/transactions`, transaction);
    return response.data;
  },

  // Get holdings
  getHoldings: async (portfolioId: number): Promise<Holding[]> => {
    const response = await api.get(`/portfolio/${portfolioId}/holdings`);
    return response.data;
  },

  // Get transactions
  getTransactions: async (portfolioId: number, limit: number = 50): Promise<Transaction[]> => {
    const response = await api.get(`/portfolio/${portfolioId}/transactions`, {
      params: { limit },
    });
    return response.data;
  },
};

export default portfolioApi;
