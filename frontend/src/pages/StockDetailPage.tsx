import { useEffect, useMemo, useState } from "react";
import { useParams } from "react-router-dom";
import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { Check, ExternalLink, Plus, RefreshCw } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import {
  useJobStatus,
  useStockDetail,
  useStockPrices,
  useSyncStockDataAsync,
} from "../hooks/useStocks";
import { useAddToWatchlist, useRemoveFromWatchlist, useWatchlist } from "../hooks/useWatchlist";
import {
  formatCompactNumber,
  formatCurrency,
  formatDateTime,
  getApiErrorMessage,
  toNumber,
} from "../utils/formatters";

export default function StockDetailPage() {
  const { ticker } = useParams();
  const stockQuery = useStockDetail(ticker);
  const pricesQuery = useStockPrices(ticker);
  const watchlistQuery = useWatchlist();
  const addToWatchlistMutation = useAddToWatchlist();
  const removeFromWatchlistMutation = useRemoveFromWatchlist();
  const refreshStockMutation = useSyncStockDataAsync();
  const [refreshJobId, setRefreshJobId] = useState<string | null>(null);
  const refreshJobQuery = useJobStatus(refreshJobId);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const stock = stockQuery.data;
  const prices = pricesQuery.data ?? [];
  const isInWatchlist = Boolean(
    watchlistQuery.data?.some((item) => item.stock.ticker === stock?.ticker),
  );
  const isRefreshing = refreshStockMutation.isPending || Boolean(refreshJobId);

  const priceChartData = useMemo(
    () =>
      prices.map((price) => ({
        close: toNumber(price.adjusted_close ?? price.close),
        date: price.date,
      })),
    [prices],
  );

  useEffect(() => {
    if (!refreshJobId) {
      return;
    }

    const status = refreshJobQuery.data?.status;

    if (status === "SUCCESS") {
      setMessage("Data refreshed successfully.");
      setRefreshJobId(null);
      void stockQuery.refetch();
      void pricesQuery.refetch();
    }

    if (status === "FAILURE") {
      setError(refreshJobQuery.data?.error ?? "Stock data refresh failed.");
      setRefreshJobId(null);
    }
  }, [pricesQuery, refreshJobId, refreshJobQuery.data, stockQuery]);

  function clearFeedback() {
    setMessage(null);
    setError(null);
  }

  function handleWatchlistToggle() {
    if (!stock) {
      return;
    }

    clearFeedback();

    if (isInWatchlist) {
      removeFromWatchlistMutation.mutate(stock.ticker, {
        onError: (mutationError) => setError(getApiErrorMessage(mutationError, "Unable to remove stock.")),
        onSuccess: () => setMessage(`${stock.ticker} removed from watchlist.`),
      });
      return;
    }

    addToWatchlistMutation.mutate(stock.ticker, {
      onError: (mutationError) => setError(getApiErrorMessage(mutationError, "Unable to add stock.")),
      onSuccess: () => setMessage(`${stock.ticker} added to watchlist.`),
    });
  }

  function handleRefreshData() {
    if (!stock) {
      return;
    }

    clearFeedback();
    refreshStockMutation.mutate(stock.ticker, {
      onError: (mutationError) =>
        setError(getApiErrorMessage(mutationError, "Unable to start stock data refresh.")),
      onSuccess: (result) => {
        setMessage(result.message);
        setRefreshJobId(result.job_id);
      },
    });
  }

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Stock Detail</p>
          <h1>{stock ? `${stock.ticker} — ${stock.company_name}` : ticker?.toUpperCase() ?? "Ticker"}</h1>
          <p className="page-header__summary">
            {stock
              ? `${stock.exchange ?? "Exchange"} • ${stock.sector ?? "Sector"} • ${stock.industry ?? "Industry"}`
              : "Company profile"}
          </p>
          {stock ? (
            <p className="sync-note">
              Provider: {stock.data_provider ?? "seeded data"} • Last price sync: {formatDateTime(stock.last_price_sync_at)}
            </p>
          ) : null}
        </div>
        {stock ? (
          <div className="page-actions">
            <Button
              disabled={isRefreshing}
              icon={<RefreshCw size={16} aria-hidden="true" />}
              onClick={handleRefreshData}
              variant="secondary"
            >
              {isRefreshing ? "Refreshing..." : "Refresh Data"}
            </Button>
            <Button
              icon={isInWatchlist ? <Check size={16} aria-hidden="true" /> : <Plus size={16} aria-hidden="true" />}
              onClick={handleWatchlistToggle}
              variant={isInWatchlist ? "secondary" : "primary"}
            >
              {isInWatchlist ? "Remove from Watchlist" : "Add to Watchlist"}
            </Button>
          </div>
        ) : null}
      </section>

      {stockQuery.isLoading ? <LoadingSpinner label="Loading stock detail" /> : null}
      {stockQuery.isError ? <ErrorMessage message="Unable to load stock detail." /> : null}
      {message ? <div className="success-message">{message}</div> : null}
      {error ? <ErrorMessage message={error} /> : null}

      {stock ? (
        <>
          <section className="metric-grid">
            <Card className="metric-card">
              <span>Current Price</span>
              <strong>{formatCurrency(stock.current_price)}</strong>
            </Card>
            <Card className="metric-card">
              <span>Market Cap</span>
              <strong>{stock.market_cap ? `$${formatCompactNumber(stock.market_cap)}` : "Unknown"}</strong>
            </Card>
            <Card className="metric-card">
              <span>Previous Close</span>
              <strong>{formatCurrency(stock.previous_close ?? stock.current_price)}</strong>
            </Card>
            <Card className="metric-card">
              <span>52-Week Range</span>
              <strong>
                {formatCurrency(stock.fifty_two_week_low)} / {formatCurrency(stock.fifty_two_week_high)}
              </strong>
            </Card>
          </section>

          <Card title="Historical Price Chart">
            {pricesQuery.isLoading ? <LoadingSpinner label="Loading historical prices" /> : null}
            {pricesQuery.isError ? <ErrorMessage message="Unable to load historical prices." /> : null}
            {priceChartData.length > 0 ? (
              <div className="price-chart">
                <ResponsiveContainer height={320} width="100%">
                  <LineChart data={priceChartData}>
                    <CartesianGrid stroke="#e4ded1" strokeDasharray="3 3" />
                    <XAxis
                      dataKey="date"
                      minTickGap={28}
                      tickFormatter={(value) => new Date(value).toLocaleDateString("en-US", { month: "short" })}
                    />
                    <YAxis
                      domain={["dataMin", "dataMax"]}
                      tickFormatter={(value) => `$${Number(value).toFixed(0)}`}
                      width={64}
                    />
                    <Tooltip
                      formatter={(value) => [formatCurrency(Number(value)), "Close"]}
                      labelFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                    />
                    <Line dataKey="close" dot={false} stroke="#136f63" strokeWidth={2.5} type="monotone" />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            ) : pricesQuery.isLoading ? null : (
              <p className="muted-text">No historical prices are stored yet. Refresh this ticker to import them.</p>
            )}
          </Card>

          <section className="content-grid">
            <Card title="Company Overview">
              <p className="muted-text">{stock.description ?? "No company description available."}</p>
              {stock.website ? (
                <a className="inline-link" href={stock.website} rel="noreferrer" target="_blank">
                  <ExternalLink size={15} aria-hidden="true" />
                  <span>Company website</span>
                </a>
              ) : null}
            </Card>
            <Card title="Profile">
              <div className="profile-list">
                <div>
                  <span>Sector</span>
                  <strong>{stock.sector ?? "Unknown"}</strong>
                </div>
                <div>
                  <span>Industry</span>
                  <strong>{stock.industry ?? "Unknown"}</strong>
                </div>
                <div>
                  <span>Country</span>
                  <strong>{stock.country ?? "Unknown"}</strong>
                </div>
                <div>
                  <span>Currency</span>
                  <strong>{stock.currency ?? "USD"}</strong>
                </div>
              </div>
            </Card>
          </section>
        </>
      ) : null}
    </div>
  );
}
