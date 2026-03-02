import axios from 'axios';
import { Thesis, ThesisCreate, ThesisHealthCheck } from '../thesis-types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const thesisApi = {
  // Create or update thesis
  createOrUpdateThesis: async (portfolioId: number, thesis: ThesisCreate): Promise<Thesis> => {
    const response = await api.post(`/portfolio/${portfolioId}/thesis`, thesis);
    return response.data;
  },

  // Get thesis for a specific symbol
  getThesis: async (portfolioId: number, symbol: string): Promise<Thesis> => {
    const response = await api.get(`/portfolio/${portfolioId}/thesis/${symbol}`);
    return response.data;
  },

  // List all theses in portfolio
  listTheses: async (portfolioId: number): Promise<Thesis[]> => {
    const response = await api.get(`/portfolio/${portfolioId}/thesis`);
    return response.data;
  },

  // Delete thesis
  deleteThesis: async (portfolioId: number, symbol: string): Promise<void> => {
    await api.delete(`/portfolio/${portfolioId}/thesis/${symbol}`);
  },

  // Check thesis health
  checkThesisHealth: async (portfolioId: number, symbol: string): Promise<ThesisHealthCheck> => {
    const response = await api.get(`/portfolio/${portfolioId}/thesis/${symbol}/health`);
    return response.data;
  },
};

export default thesisApi;
