export interface PortfolioHolding {
  id: number;
  userId: number;
  stockId: number;
  shares: number;
  averageCost: number;
  createdAt: string;
  updatedAt: string;
}

export interface PortfolioAnalytics {
  totalValue: number;
  totalCost: number;
  unrealizedGainLoss: number;
  allocationBySector: Record<string, number>;
}
