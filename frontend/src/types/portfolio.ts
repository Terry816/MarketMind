import type { Stock } from "./stock";

export interface PortfolioHolding {
  id: number;
  stock: Stock;
  shares: number;
  average_cost: number;
  current_price: number;
  total_cost: number;
  current_value: number;
  unrealized_gain_loss: number;
  unrealized_gain_loss_percent: number;
  created_at: string;
  updated_at: string;
}

export interface PortfolioHoldingCreate {
  ticker: string;
  shares: number;
  average_cost: number;
}

export interface PortfolioHoldingUpdate {
  shares: number;
  average_cost: number;
}

export interface PortfolioAllocationItem {
  ticker: string;
  company_name: string;
  current_value: number;
  allocation_percent: number;
}

export interface PortfolioPerformanceItem {
  ticker: string;
  company_name: string;
  unrealized_gain_loss: number;
  unrealized_gain_loss_percent: number;
}

export interface PortfolioAnalytics {
  total_invested: number;
  total_current_value: number;
  total_unrealized_gain_loss: number;
  total_unrealized_gain_loss_percent: number;
  holdings_count: number;
  allocation: PortfolioAllocationItem[];
  top_winner: PortfolioPerformanceItem | null;
  top_loser: PortfolioPerformanceItem | null;
}
