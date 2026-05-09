import { FormEvent, useState } from "react";
import { Link } from "react-router-dom";
import { Eye, Plus, Search } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { useStockSearch } from "../hooks/useStocks";
import { useAddToWatchlist } from "../hooks/useWatchlist";
import { formatCurrency, getApiErrorMessage } from "../utils/formatters";

export default function StockSearchPage() {
  const [query, setQuery] = useState("");
  const [submittedQuery, setSubmittedQuery] = useState("");
  const [message, setMessage] = useState<string | null>(null);
  const stockSearchQuery = useStockSearch(submittedQuery);
  const addToWatchlistMutation = useAddToWatchlist();

  function handleSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage(null);
    setSubmittedQuery(query.trim());
  }

  function handleAddToWatchlist(ticker: string) {
    setMessage(null);
    addToWatchlistMutation.mutate(ticker, {
      onError: (error) => setMessage(getApiErrorMessage(error, "Unable to add stock to watchlist.")),
      onSuccess: () => setMessage(`${ticker} added to watchlist.`),
    });
  }

  const stocks = stockSearchQuery.data ?? [];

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

      {message ? (
        message.toLowerCase().includes("unable") ? (
          <ErrorMessage message={message} />
        ) : (
          <div className="success-message">{message}</div>
        )
      ) : null}

      {stockSearchQuery.isLoading ? <LoadingSpinner label="Searching stocks" /> : null}

      {stockSearchQuery.isError ? <ErrorMessage message="Unable to search stocks." /> : null}

      {submittedQuery && !stockSearchQuery.isLoading && stocks.length === 0 ? (
        <Card>
          <p className="muted-text">No stocks found.</p>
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
