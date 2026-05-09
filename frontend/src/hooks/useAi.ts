import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
  generatePortfolioSummary,
  generateStockSummary,
  getLatestPortfolioSummary,
  getLatestStockSummary,
} from "../services/aiService";

export const aiSummaryQueryKey = ["ai", "summaries"];

export function useLatestStockSummary(ticker: string | null) {
  return useQuery({
    queryKey: ["ai", "summaries", "stock", ticker?.toUpperCase()],
    queryFn: () => getLatestStockSummary(ticker ?? ""),
    enabled: Boolean(ticker),
    retry: false,
  });
}

export function useLatestPortfolioSummary() {
  return useQuery({
    queryKey: ["ai", "summaries", "portfolio"],
    queryFn: getLatestPortfolioSummary,
    retry: false,
  });
}

export function useGenerateStockSummary() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: generateStockSummary,
    onSuccess: (summary) => {
      void queryClient.invalidateQueries({
        queryKey: ["ai", "summaries", "stock", summary.input_snapshot?.ticker],
      });
    },
  });
}

export function useGeneratePortfolioSummary() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: generatePortfolioSummary,
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["ai", "summaries", "portfolio"] });
    },
  });
}
