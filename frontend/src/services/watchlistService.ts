import { apiClient } from "./apiClient";
import type { WatchlistItem } from "../types/stock";

export async function getWatchlist(): Promise<WatchlistItem[]> {
  const response = await apiClient.get<WatchlistItem[]>("/watchlist");
  return response.data;
}

export async function addToWatchlist(ticker: string): Promise<WatchlistItem> {
  const response = await apiClient.post<WatchlistItem>(`/watchlist/${ticker.toUpperCase()}`);
  return response.data;
}

export async function removeFromWatchlist(ticker: string): Promise<{ message: string }> {
  const response = await apiClient.delete<{ message: string }>(`/watchlist/${ticker.toUpperCase()}`);
  return response.data;
}
