import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
  addPortfolioHolding,
  deletePortfolioHolding,
  getPortfolioAnalytics,
  getPortfolioHoldings,
  updatePortfolioHolding,
} from "../services/portfolioService";
import type { PortfolioHoldingCreate, PortfolioHoldingUpdate } from "../types/portfolio";

export const portfolioHoldingsQueryKey = ["portfolio", "holdings"];
export const portfolioAnalyticsQueryKey = ["portfolio", "analytics"];

function useInvalidatePortfolio() {
  const queryClient = useQueryClient();

  return () => {
    void queryClient.invalidateQueries({ queryKey: portfolioHoldingsQueryKey });
    void queryClient.invalidateQueries({ queryKey: portfolioAnalyticsQueryKey });
  };
}

export function usePortfolioHoldings() {
  return useQuery({
    queryKey: portfolioHoldingsQueryKey,
    queryFn: getPortfolioHoldings,
  });
}

export function usePortfolioAnalytics() {
  return useQuery({
    queryKey: portfolioAnalyticsQueryKey,
    queryFn: getPortfolioAnalytics,
  });
}

export function useAddPortfolioHolding() {
  const invalidatePortfolio = useInvalidatePortfolio();

  return useMutation({
    mutationFn: (payload: PortfolioHoldingCreate) => addPortfolioHolding(payload),
    onSuccess: invalidatePortfolio,
  });
}

export function useUpdatePortfolioHolding() {
  const invalidatePortfolio = useInvalidatePortfolio();

  return useMutation({
    mutationFn: ({ holdingId, payload }: { holdingId: number; payload: PortfolioHoldingUpdate }) =>
      updatePortfolioHolding(holdingId, payload),
    onSuccess: invalidatePortfolio,
  });
}

export function useDeletePortfolioHolding() {
  const invalidatePortfolio = useInvalidatePortfolio();

  return useMutation({
    mutationFn: deletePortfolioHolding,
    onSuccess: invalidatePortfolio,
  });
}
