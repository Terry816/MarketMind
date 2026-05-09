import { apiClient } from "./apiClient";
import type { AiSummary } from "../types/ai";

export async function generateStockSummary(ticker: string): Promise<AiSummary> {
  const response = await apiClient.post<AiSummary>(`/ai/stocks/${ticker.toUpperCase()}/summary`);
  return response.data;
}

export async function getLatestStockSummary(ticker: string): Promise<AiSummary> {
  const response = await apiClient.get<AiSummary>(`/ai/stocks/${ticker.toUpperCase()}/summary`);
  return response.data;
}

export async function generatePortfolioSummary(): Promise<AiSummary> {
  const response = await apiClient.post<AiSummary>("/ai/portfolio/summary");
  return response.data;
}

export async function getLatestPortfolioSummary(): Promise<AiSummary> {
  const response = await apiClient.get<AiSummary>("/ai/portfolio/summary");
  return response.data;
}
