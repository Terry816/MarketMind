import { apiClient } from "./apiClient";
import type { HealthCheckResponse } from "../types/api";

export async function getHealth(): Promise<HealthCheckResponse> {
  const response = await apiClient.get<HealthCheckResponse>("/health");
  return response.data;
}
