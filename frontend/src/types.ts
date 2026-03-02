export interface StockQuote {
  symbol: string;
  name: string;
  price: number;
  change: number;
  change_percent: number;
  volume?: number;
  market_cap?: number;
  pe_ratio?: number;
  dividend_yield?: number;
  fifty_two_week_high?: number;
  fifty_two_week_low?: number;
}

export interface StockData {
  symbol: string;
  name: string;
  quote: StockQuote;
  about?: string;
  sector?: string;
  industry?: string;
}

export interface NewsArticle {
  title: string;
  source: string;
  url: string;
  published_at: string;
  description?: string;
  image_url?: string;
  sentiment?: string;
}

export interface NewsResponse {
  articles: NewsArticle[];
  total: number;
}

export interface AISummary {
  summary: string;
  key_points: string[];
  sentiment: string;
  risks?: string[];
  opportunities?: string[];
}
