import { useParams } from "react-router-dom";
import { Check, Plus, Star } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { useStockDetail } from "../hooks/useStocks";
import { useAddToWatchlist, useRemoveFromWatchlist, useWatchlist } from "../hooks/useWatchlist";
import { formatCurrency, getApiErrorMessage } from "../utils/formatters";
import { useState } from "react";

export default function StockDetailPage() {
  const { ticker } = useParams();
  const stockQuery = useStockDetail(ticker);
  const watchlistQuery = useWatchlist();
  const addToWatchlistMutation = useAddToWatchlist();
  const removeFromWatchlistMutation = useRemoveFromWatchlist();
  const [message, setMessage] = useState<string | null>(null);
  const stock = stockQuery.data;
  const isInWatchlist = Boolean(
    watchlistQuery.data?.some((item) => item.stock.ticker === stock?.ticker),
  );

  function handleWatchlistToggle() {
    if (!stock) {
      return;
    }

    setMessage(null);

    if (isInWatchlist) {
      removeFromWatchlistMutation.mutate(stock.ticker, {
        onError: (error) => setMessage(getApiErrorMessage(error, "Unable to remove stock.")),
        onSuccess: () => setMessage(`${stock.ticker} removed from watchlist.`),
      });
      return;
    }

    addToWatchlistMutation.mutate(stock.ticker, {
      onError: (error) => setMessage(getApiErrorMessage(error, "Unable to add stock.")),
      onSuccess: () => setMessage(`${stock.ticker} added to watchlist.`),
    });
  }

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Stock Detail</p>
          <h1>{stock?.ticker ?? ticker?.toUpperCase() ?? "Ticker"}</h1>
          <p className="page-header__summary">
            {stock ? `${stock.company_name} • ${stock.exchange ?? "Exchange"}` : "Company profile"}
          </p>
        </div>
        {stock ? (
          <Button
            icon={isInWatchlist ? <Check size={16} aria-hidden="true" /> : <Plus size={16} aria-hidden="true" />}
            onClick={handleWatchlistToggle}
            variant={isInWatchlist ? "secondary" : "primary"}
          >
            {isInWatchlist ? "Remove from Watchlist" : "Add to Watchlist"}
          </Button>
        ) : null}
      </section>

      {stockQuery.isLoading ? <LoadingSpinner label="Loading stock detail" /> : null}
      {stockQuery.isError ? <ErrorMessage message="Unable to load stock detail." /> : null}
      {message ? <div className="success-message">{message}</div> : null}

      {stock ? (
        <>
          <section className="metric-grid">
            <Card className="metric-card">
              <span>Current Price</span>
              <strong>{formatCurrency(stock.current_price)}</strong>
            </Card>
            <Card className="metric-card">
              <span>Sector</span>
              <strong>{stock.sector ?? "Unknown"}</strong>
            </Card>
            <Card className="metric-card">
              <span>Industry</span>
              <strong>{stock.industry ?? "Unknown"}</strong>
            </Card>
          </section>

          <section className="content-grid">
            <Card title="Company Overview">
              <p className="muted-text">{stock.description ?? "No company description available."}</p>
            </Card>
            <Card title="Key Metrics Coming Soon">
              <p className="muted-text">
                Fundamentals will be powered by the market data ingestion pipeline in Phase 3.
              </p>
            </Card>
          </section>

          <Card title="Historical Price Chart Coming Soon">
            <div className="chart-placeholder">
              <Star size={22} aria-hidden="true" />
              <p>Historical prices will be connected after live market data ingestion is added.</p>
            </div>
          </Card>
        </>
      ) : null}
    </div>
  );
}
