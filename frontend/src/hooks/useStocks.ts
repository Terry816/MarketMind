import { useQuery } from "@tanstack/react-query";

import { getStockByTicker, searchStocks } from "../services/stockService";

export function useStockSearch(query: string) {
  return useQuery({
    queryKey: ["stocks", "search", query],
    queryFn: () => searchStocks(query),
    enabled: query.trim().length > 0,
  });
}

export function useStockDetail(ticker: string | undefined) {
  return useQuery({
    queryKey: ["stocks", ticker?.toUpperCase()],
    queryFn: () => getStockByTicker(ticker ?? ""),
    enabled: Boolean(ticker),
  });
}
