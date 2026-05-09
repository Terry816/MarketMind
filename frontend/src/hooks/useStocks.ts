import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { portfolioAnalyticsQueryKey } from "./usePortfolio";
import {
  getJobStatus,
  getPopularStocks,
  getStockByTicker,
  getStockPrices,
  searchStocks,
  syncStockData,
  syncStockDataAsync,
} from "../services/stockService";

export const stockQueryKey = ["stocks"];
export const stockPricesQueryKey = ["stocks", "prices"];

function useInvalidateStockData() {
  const queryClient = useQueryClient();

  return (ticker: string) => {
    const normalizedTicker = ticker.toUpperCase();
    void queryClient.invalidateQueries({ queryKey: stockQueryKey });
    void queryClient.invalidateQueries({ queryKey: ["stocks", normalizedTicker] });
    void queryClient.invalidateQueries({ queryKey: ["stocks", "prices", normalizedTicker] });
    void queryClient.invalidateQueries({ queryKey: portfolioAnalyticsQueryKey });
  };
}

export function useStockSearch(query: string) {
  return useQuery({
    queryKey: ["stocks", "search", query],
    queryFn: () => searchStocks(query),
    enabled: query.trim().length > 0,
  });
}

export function usePopularStocks() {
  return useQuery({
    queryKey: ["stocks", "popular"],
    queryFn: getPopularStocks,
  });
}

export function useStockDetail(ticker: string | undefined) {
  return useQuery({
    queryKey: ["stocks", ticker?.toUpperCase()],
    queryFn: () => getStockByTicker(ticker ?? ""),
    enabled: Boolean(ticker),
  });
}

export function useStockPrices(ticker: string | undefined, range = "1y") {
  return useQuery({
    queryKey: ["stocks", "prices", ticker?.toUpperCase(), range],
    queryFn: () => getStockPrices(ticker ?? "", range),
    enabled: Boolean(ticker),
  });
}

export function useSyncStockData() {
  const invalidateStockData = useInvalidateStockData();

  return useMutation({
    mutationFn: syncStockData,
    onSuccess: (result) => invalidateStockData(result.ticker),
  });
}

export function useSyncStockDataAsync() {
  return useMutation({
    mutationFn: syncStockDataAsync,
  });
}

export function useJobStatus(jobId: string | null) {
  return useQuery({
    queryKey: ["jobs", jobId],
    queryFn: () => getJobStatus(jobId ?? ""),
    enabled: Boolean(jobId),
    refetchInterval: (query) => {
      const status = query.state.data?.status;
      return status === "SUCCESS" || status === "FAILURE" ? false : 2000;
    },
  });
}
