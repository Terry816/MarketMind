import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { addToWatchlist, getWatchlist, removeFromWatchlist } from "../services/watchlistService";

export const watchlistQueryKey = ["watchlist"];

export function useWatchlist() {
  return useQuery({
    queryKey: watchlistQueryKey,
    queryFn: getWatchlist,
  });
}

export function useAddToWatchlist() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: addToWatchlist,
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: watchlistQueryKey });
    },
  });
}

export function useRemoveFromWatchlist() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: removeFromWatchlist,
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: watchlistQueryKey });
    },
  });
}
