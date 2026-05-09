import { Link } from "react-router-dom";
import { Eye, Trash2 } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { useRemoveFromWatchlist, useWatchlist } from "../hooks/useWatchlist";
import { formatCurrency, getApiErrorMessage } from "../utils/formatters";
import { useState } from "react";

export default function WatchlistPage() {
  const watchlistQuery = useWatchlist();
  const removeMutation = useRemoveFromWatchlist();
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const watchlist = watchlistQuery.data ?? [];

  function handleRemove(ticker: string) {
    setMessage(null);
    setError(null);
    removeMutation.mutate(ticker, {
      onError: (mutationError) => {
        setError(getApiErrorMessage(mutationError, "Unable to remove stock from watchlist."));
      },
      onSuccess: () => {
        setMessage(`${ticker} removed from watchlist.`);
      },
    });
  }

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Saved Research</p>
          <h1>My Watchlist</h1>
          <p className="page-header__summary">Track companies you want to research.</p>
        </div>
      </section>

      {message ? <div className="success-message">{message}</div> : null}
      {error ? <ErrorMessage message={error} /> : null}
      {watchlistQuery.isLoading ? <LoadingSpinner label="Loading watchlist" /> : null}
      {watchlistQuery.isError ? <ErrorMessage message="Unable to load watchlist." /> : null}

      {!watchlistQuery.isLoading && watchlist.length === 0 ? (
        <Card>
          <p className="muted-text">No saved stocks yet. Search for companies to start your watchlist.</p>
        </Card>
      ) : null}

      <section className="stock-grid" aria-label="Saved stocks">
        {watchlist.map((item) => (
          <Card className="stock-card" key={item.id}>
            <div className="stock-card__header">
              <div>
                <p className="stock-card__ticker">{item.stock.ticker}</p>
                <h2>{item.stock.company_name}</h2>
              </div>
              <span>{formatCurrency(item.stock.current_price)}</span>
            </div>
            <p className="stock-card__meta">
              {item.stock.exchange ?? "Exchange"} • {item.stock.sector ?? "Sector"} •{" "}
              {item.stock.industry ?? "Industry"}
            </p>
            <div className="stock-card__actions">
              <Link className="button button--secondary" to={`/stocks/${item.stock.ticker}`}>
                <Eye size={16} aria-hidden="true" />
                <span>View Details</span>
              </Link>
              <Button
                icon={<Trash2 size={16} aria-hidden="true" />}
                onClick={() => handleRemove(item.stock.ticker)}
                variant="ghost"
              >
                Remove
              </Button>
            </div>
          </Card>
        ))}
      </section>
    </div>
  );
}
