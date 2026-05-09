import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Database, Eye, Plus, Search } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { usePopularStocks, useStockSearch, useSyncStockData } from "../hooks/useStocks";
import { useAddToWatchlist } from "../hooks/useWatchlist";
import { formatCurrency, getApiErrorMessage } from "../utils/formatters";

const FALLBACK_POPULAR_TICKERS = ["AAPL", "MSFT", "NVDA", "TSLA", "GOOGL", "AMZN"];

export default function StockSearchPage() {
  const navigate = useNavigate();
  const [query, setQuery] = useState("");
  const [submittedQuery, setSubmittedQuery] = useState("");
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const popularStocksQuery = usePopularStocks();
  const stockSearchQuery = useStockSearch(submittedQuery);
  const syncStockMutation = useSyncStockData();
  const addToWatchlistMutation = useAddToWatchlist();

  function handleSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage(null);
    setError(null);
    setSubmittedQuery(query.trim());
  }

  function handleAddToWatchlist(ticker: string) {
    setMessage(null);
    setError(null);
    addToWatchlistMutation.mutate(ticker, {
      onError: (mutationError) => setError(getApiErrorMessage(mutationError, "Unable to add stock to watchlist.")),
      onSuccess: () => setMessage(`${ticker} added to watchlist.`),
    });
  }

  function handleQuickSearch(ticker: string) {
    setQuery(ticker);
    setSubmittedQuery(ticker);
    setMessage(null);
    setError(null);
  }

  function handleImportStock(ticker: string) {
    setMessage(null);
    setError(null);
    syncStockMutation.mutate(ticker, {
      onError: (mutationError) =>
        setError(getApiErrorMessage(mutationError, "Unable to import ticker. Please check the symbol and try again.")),
      onSuccess: (result) => {
        setMessage(`${result.ticker} imported with ${result.price_rows_synced} historical price rows.`);
        navigate(`/stocks/${result.ticker}`);
      },
    });
  }

  const stocks = stockSearchQuery.data ?? [];
  const importTicker = submittedQuery.trim().toUpperCase().replace(/[^A-Z.-]/g, "");
  const popularStocks = popularStocksQuery.data ?? [];
  const popularTickers = popularStocks.length > 0 ? popularStocks.map((stock) => stock.ticker) : FALLBACK_POPULAR_TICKERS;

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Research</p>
          <h1>Stock Research</h1>
          <p className="page-header__summary">Search companies by ticker or name.</p>
        </div>
      </section>

      <Card>
        <form className="search-form" onSubmit={handleSearch}>
          <label className="field search-form__input">
            <span>Search</span>
            <input
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search by ticker or company name, e.g. AAPL or Apple"
              value={query}
            />
          </label>
          <Button icon={<Search size={16} aria-hidden="true" />} type="submit">
            Search
          </Button>
        </form>
      </Card>

      <Card title="Popular Stocks">
        <div className="chip-row">
          {popularTickers.map((ticker) => (
            <button className="ticker-chip" key={ticker} onClick={() => handleQuickSearch(ticker)} type="button">
              {ticker}
            </button>
          ))}
        </div>
      </Card>

      {message ? <div className="success-message">{message}</div> : null}
      {error ? <ErrorMessage message={error} /> : null}

      {stockSearchQuery.isLoading ? <LoadingSpinner label="Searching stocks" /> : null}
      {syncStockMutation.isPending ? <LoadingSpinner label="Importing company profile and historical price data" /> : null}

      {stockSearchQuery.isError ? <ErrorMessage message="Unable to search stocks." /> : null}

      {submittedQuery && !stockSearchQuery.isLoading && stocks.length === 0 ? (
        <Card title="Import Stock Data">
          <p className="muted-text">
            We do not have {importTicker || "that ticker"} yet. Import the company profile and historical prices from the configured market data provider.
          </p>
          {importTicker ? (
            <div className="card-actions">
              <Button
                disabled={syncStockMutation.isPending}
                icon={<Database size={16} aria-hidden="true" />}
                onClick={() => handleImportStock(importTicker)}
              >
                Import Stock Data
              </Button>
            </div>
          ) : null}
        </Card>
      ) : null}

      <section className="stock-grid" aria-label="Stock search results">
        {stocks.map((stock) => (
          <Card className="stock-card" key={stock.id}>
            <div className="stock-card__header">
              <div>
                <p className="stock-card__ticker">{stock.ticker}</p>
                <h2>{stock.company_name}</h2>
              </div>
              <span>{formatCurrency(stock.current_price)}</span>
            </div>
            <p className="stock-card__meta">
              {stock.exchange ?? "Exchange"} • {stock.sector ?? "Sector"} • {stock.industry ?? "Industry"}
            </p>
            <div className="stock-card__actions">
              <Link className="button button--secondary" to={`/stocks/${stock.ticker}`}>
                <Eye size={16} aria-hidden="true" />
                <span>View Details</span>
              </Link>
              <Button
                icon={<Plus size={16} aria-hidden="true" />}
                onClick={() => handleAddToWatchlist(stock.ticker)}
                variant="primary"
              >
                Add to Watchlist
              </Button>
            </div>
          </Card>
        ))}
      </section>
    </div>
  );
}
