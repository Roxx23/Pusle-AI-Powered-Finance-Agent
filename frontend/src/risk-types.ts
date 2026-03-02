export type RiskCategory = 
  | 'regulatory' 
  | 'competitive' 
  | 'macro' 
  | 'operational' 
  | 'financial';

export type RiskSeverity = 
  | 'low' 
  | 'medium' 
  | 'high' 
  | 'critical';

export interface Risk {
  id: number;
  portfolio_id: number;
  symbol: string;
  category: RiskCategory;
  severity: RiskSeverity;
  description: string;
  detected_at: string;
  resolved: boolean;
  resolved_at?: string;
}
