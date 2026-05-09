export interface Stock {
  id: number;
  ticker: string;
  companyName: string;
  exchange?: string;
  sector?: string;
  industry?: string;
  description?: string;
}

export interface StockPrice {
  id: number;
  stockId: number;
  date: string;
  open: number;
  high: number;
  low: number;
  close: number;
  adjustedClose?: number;
  volume?: number;
}
