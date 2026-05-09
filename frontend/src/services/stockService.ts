export const stockService = {
  phase: "planned",
  endpoints: [
    "GET /stocks/search",
    "GET /stocks/{ticker}",
    "GET /stocks/{ticker}/prices",
    "GET /stocks/{ticker}/fundamentals",
  ],
};
