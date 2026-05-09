export interface HealthCheckResponse {
  status: string;
  service: string;
  version: string;
  database: string;
}

export interface ApiError {
  message: string;
  statusCode?: number;
}
