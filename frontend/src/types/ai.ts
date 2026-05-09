export type AiSummaryType = "stock_summary" | "portfolio_summary" | "risk_summary" | "news_summary";

export interface AiSummary {
  id: number;
  userId: number;
  stockId?: number;
  summaryType: AiSummaryType;
  promptVersion: string;
  content: string;
  createdAt: string;
}
