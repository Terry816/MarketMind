import { apiClient } from "./apiClient";
import type {
  PortfolioAnalytics,
  PortfolioHolding,
  PortfolioHoldingCreate,
  PortfolioHoldingUpdate,
} from "../types/portfolio";

export async function getPortfolioHoldings(): Promise<PortfolioHolding[]> {
  const response = await apiClient.get<PortfolioHolding[]>("/portfolio/holdings");
  return response.data;
}

export async function addPortfolioHolding(payload: PortfolioHoldingCreate): Promise<PortfolioHolding> {
  const response = await apiClient.post<PortfolioHolding>("/portfolio/holdings", payload);
  return response.data;
}

export async function updatePortfolioHolding(
  holdingId: number,
  payload: PortfolioHoldingUpdate,
): Promise<PortfolioHolding> {
  const response = await apiClient.put<PortfolioHolding>(`/portfolio/holdings/${holdingId}`, payload);
  return response.data;
}

export async function deletePortfolioHolding(holdingId: number): Promise<{ message: string }> {
  const response = await apiClient.delete<{ message: string }>(`/portfolio/holdings/${holdingId}`);
  return response.data;
}

export async function getPortfolioAnalytics(): Promise<PortfolioAnalytics> {
  const response = await apiClient.get<PortfolioAnalytics>("/portfolio/analytics");
  return response.data;
}
