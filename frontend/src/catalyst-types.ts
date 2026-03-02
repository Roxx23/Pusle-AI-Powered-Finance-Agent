export type CatalystType = 
  | 'earnings' 
  | 'product_launch' 
  | 'acquisition' 
  | 'regulatory_approval' 
  | 'partnership';

export interface Catalyst {
  id: number;
  portfolio_id: number;
  symbol: string;
  type: CatalystType;
  description: string;
  event_date?: string;
  detected_at: string;
}
