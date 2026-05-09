import { useCallback, useEffect, useState } from "react";
import axios from "axios";

import { getHealth } from "../services/healthService";
import type { HealthCheckResponse } from "../types/api";

interface HealthState {
  data: HealthCheckResponse | null;
  error: string | null;
  isLoading: boolean;
}

function getErrorMessage(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;

    if (typeof detail === "string") {
      return detail;
    }

    if (detail && typeof detail === "object" && "database" in detail) {
      return `API reachable, database ${String(detail.database)}`;
    }

    return error.message;
  }

  if (error instanceof Error) {
    return error.message;
  }

  return "Unable to reach the API";
}

export function useHealthCheck() {
  const [state, setState] = useState<HealthState>({
    data: null,
    error: null,
    isLoading: true,
  });

  const refetch = useCallback(async () => {
    setState((current) => ({ ...current, error: null, isLoading: true }));

    try {
      const data = await getHealth();
      setState({ data, error: null, isLoading: false });
    } catch (error) {
      setState({ data: null, error: getErrorMessage(error), isLoading: false });
    }
  }, []);

  useEffect(() => {
    void refetch();
  }, [refetch]);

  return { ...state, refetch };
}
