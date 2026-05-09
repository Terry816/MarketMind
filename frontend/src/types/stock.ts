export interface Stock {
  id: number;
  ticker: string;
  company_name: string;
  exchange?: string;
  currency?: string;
  sector?: string;
  industry?: string;
  country?: string;
  website?: string;
  description?: string;
  market_cap?: number;
  current_price: number | string;
  previous_close?: number | string;
  fifty_two_week_high?: number | string;
  fifty_two_week_low?: number | string;
  data_provider?: string;
  last_profile_sync_at?: string;
  last_price_sync_at?: string;
  created_at?: string;
  updated_at?: string;
}

export interface StockPrice {
  date: string;
  open: number | string;
  high: number | string;
  low: number | string;
  close: number | string;
  adjusted_close?: number | string;
  volume?: number;
}

export interface StockSyncResponse {
  ticker: string;
  profile_synced: boolean;
  price_rows_synced: number;
  provider: string;
}

export interface StockAsyncSyncResponse {
  job_id: string;
  status: string;
  message: string;
}

export interface JobStatus {
  job_id: string;
  status: "PENDING" | "STARTED" | "SUCCESS" | "FAILURE" | "RETRY" | string;
  result?: StockSyncResponse | Record<string, unknown>;
  error?: string;
}

export interface WatchlistItem {
  id: number;
  stock: Stock;
  created_at: string;
}
