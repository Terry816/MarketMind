import { apiClient } from "./apiClient";
import type {
  JobStatus,
  Stock,
  StockAsyncSyncResponse,
  StockPrice,
  StockSyncResponse,
} from "../types/stock";

export async function searchStocks(query: string): Promise<Stock[]> {
  const response = await apiClient.get<Stock[]>("/stocks/search", {
    params: { query },
  });
  return response.data;
}

export async function getPopularStocks(): Promise<Stock[]> {
  const response = await apiClient.get<Stock[]>("/stocks/popular");
  return response.data;
}

export async function getStockByTicker(ticker: string): Promise<Stock> {
  const response = await apiClient.get<Stock>(`/stocks/${ticker.toUpperCase()}`);
  return response.data;
}

export async function getStockPrices(ticker: string, range = "1y"): Promise<StockPrice[]> {
  const response = await apiClient.get<StockPrice[]>(`/stocks/${ticker.toUpperCase()}/prices`, {
    params: { range },
  });
  return response.data;
}

export async function syncStockData(ticker: string): Promise<StockSyncResponse> {
  const response = await apiClient.post<StockSyncResponse>(`/stocks/${ticker.toUpperCase()}/sync`);
  return response.data;
}

export async function syncStockDataAsync(ticker: string): Promise<StockAsyncSyncResponse> {
  const response = await apiClient.post<StockAsyncSyncResponse>(`/stocks/${ticker.toUpperCase()}/sync-async`);
  return response.data;
}

export async function getJobStatus(jobId: string): Promise<JobStatus> {
  const response = await apiClient.get<JobStatus>(`/jobs/${jobId}`);
  return response.data;
}
