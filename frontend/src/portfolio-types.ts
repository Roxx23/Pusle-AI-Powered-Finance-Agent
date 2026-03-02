export interface Portfolio {
  id: number;
  name: string;
  total_value: number | null;
  total_cost: number | null;
  total_gain_loss: number | null;
  total_gain_loss_percent: number | null;
  holdings_count: number;
  created_at: string;
  updated_at: string;
}

export interface Holding {
  id: number;
  symbol: string;
  shares: number;
  average_cost: number;
  current_price: number | null;
  market_value: number | null;
  total_cost: number | null;
  gain_loss: number | null;
  gain_loss_percent: number | null;
}

export interface Transaction {
  id: number;
  portfolio_id: number;
  symbol: string;
  transaction_type: string;
  shares: number;
  price: number;
  total: number;
  date: string;
  notes: string | null;
}

export interface PortfolioDetail {
  id: number;
  name: string;
  holdings: Holding[];
  recent_transactions: Transaction[];
  total_value: number | null;
  total_cost: number | null;
  total_gain_loss: number | null;
  total_gain_loss_percent: number | null;
  created_at: string;
  updated_at: string;
}

export interface TransactionCreate {
  symbol: string;
  transaction_type: "buy" | "sell";
  shares: number;
  price: number;
  date?: string;
  notes?: string;
}
