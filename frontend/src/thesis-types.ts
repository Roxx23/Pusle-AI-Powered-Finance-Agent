export interface Thesis {
  id: number;
  portfolio_id: number;
  symbol: string;
  content: string;
  created_at: string;
  updated_at: string;
  last_checked_at: string | null;
  health_status: 'valid' | 'watch' | 'challenged' | 'unknown';
  health_notes: string | null;
}

export interface ThesisCreate {
  symbol: string;
  content: string;
}

export interface ThesisHealthCheck {
  symbol: string;
  health_status: 'valid' | 'watch' | 'challenged' | 'unknown';
  health_score: number;
  summary: string;
  concerns: string[];
  supporting_evidence: string[];
}
