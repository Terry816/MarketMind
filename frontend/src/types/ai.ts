export type AiSummaryType = "stock_summary" | "portfolio_summary" | "risk_summary" | "news_summary";

export interface AiSummary {
  id: number;
  user_id: number;
  stock_id?: number;
  summary_type: AiSummaryType;
  prompt_version: string;
  model?: string;
  content: string;
  input_snapshot?: Record<string, unknown>;
  created_at: string;
}
