import { apiClient } from "./apiClient";
import type { Stock } from "../types/stock";

export async function searchStocks(query: string): Promise<Stock[]> {
  const response = await apiClient.get<Stock[]>("/stocks/search", {
    params: { query },
  });
  return response.data;
}

export async function getStockByTicker(ticker: string): Promise<Stock> {
  const response = await apiClient.get<Stock>(`/stocks/${ticker.toUpperCase()}`);
  return response.data;
}
