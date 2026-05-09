export interface Stock {
  id: number;
  ticker: string;
  company_name: string;
  exchange?: string;
  sector?: string;
  industry?: string;
  description?: string;
  current_price: number | string;
  created_at?: string;
  updated_at?: string;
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

export interface WatchlistItem {
  id: number;
  stock: Stock;
  created_at: string;
}
