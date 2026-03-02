import axios from 'axios';
import { StockData, StockQuote, NewsResponse, AISummary } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const stockApi = {
  getStock: async (symbol: string): Promise<StockData> => {
    const response = await api.get(`/stocks/${symbol}`);
    return response.data;
  },

  getQuote: async (symbol: string): Promise<StockQuote> => {
    const response = await api.get(`/stocks/${symbol}/quote`);
    return response.data;
  },
};

export const newsApi = {
  getNews: async (query: string, limit: number = 20): Promise<NewsResponse> => {
    const response = await api.get('/news', {
      params: { query, limit },
    });
    return response.data;
  },
};

export const aiApi = {
  summarizeNews: async (symbol: string, limit: number = 10): Promise<AISummary> => {
    const response = await api.get('/ai/summarize-news', {
      params: { symbol, limit },
    });
    return response.data;
  },

  summarizeText: async (text: string, context?: string): Promise<AISummary> => {
    const response = await api.post('/ai/summarize', { text, context });
    return response.data;
  },
};

export default api;
