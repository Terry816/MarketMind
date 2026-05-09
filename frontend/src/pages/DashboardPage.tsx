import { Link } from "react-router-dom";
import { Search, Star, WalletCards } from "lucide-react";

import Card from "../components/common/Card";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { usePortfolioAnalytics } from "../hooks/usePortfolio";
import { useWatchlist } from "../hooks/useWatchlist";
import { useAuthStore } from "../stores/authStore";
import { formatCurrency, formatGainLoss, formatPercent } from "../utils/formatters";

export default function DashboardPage() {
  const user = useAuthStore((state) => state.user);
  const analyticsQuery = usePortfolioAnalytics();
  const watchlistQuery = useWatchlist();
  const analytics = analyticsQuery.data;
  const watchlist = watchlistQuery.data ?? [];

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Overview</p>
          <h1>Dashboard</h1>
          <p className="page-header__summary">
            Welcome back, {user?.first_name ?? "investor"}. Review your portfolio and saved research.
          </p>
        </div>
      </section>

      <section className="metric-grid">
        <Card className="metric-card">
          <span>Total Value</span>
          <strong>
            {analyticsQuery.isLoading ? (
              <LoadingSpinner label="Loading portfolio value" />
            ) : (
              formatCurrency(analytics?.total_current_value ?? 0)
            )}
          </strong>
        </Card>
        <Card className="metric-card">
          <span>Total Gain/Loss</span>
          <strong className={(analytics?.total_unrealized_gain_loss ?? 0) >= 0 ? "gain" : "loss"}>
            {formatGainLoss(analytics?.total_unrealized_gain_loss ?? 0)} (
            {formatPercent(analytics?.total_unrealized_gain_loss_percent ?? 0)})
          </strong>
        </Card>
        <Card className="metric-card">
          <span>Holdings</span>
          <strong>{analytics?.holdings_count ?? 0}</strong>
        </Card>
      </section>

      <section className="dashboard-grid">
        <Card title="Watchlist">
          {watchlistQuery.isLoading ? (
            <LoadingSpinner label="Loading watchlist" />
          ) : watchlist.length > 0 ? (
            <div className="compact-list">
              {watchlist.slice(0, 5).map((item) => (
                <Link className="compact-row" key={item.id} to={`/stocks/${item.stock.ticker}`}>
                  <strong>{item.stock.ticker}</strong>
                  <span>{item.stock.company_name}</span>
                </Link>
              ))}
            </div>
          ) : (
            <p className="muted-text">No saved stocks yet.</p>
          )}
        </Card>

        <Card title="Portfolio Signals">
          <div className="signal-grid">
            <div>
              <span className="signal-label">Top Winner</span>
              <strong>{analytics?.top_winner?.ticker ?? "None"}</strong>
              <p className="gain">
                {analytics?.top_winner
                  ? formatPercent(analytics.top_winner.unrealized_gain_loss_percent)
                  : "+0.00%"}
              </p>
            </div>
            <div>
              <span className="signal-label">Top Loser</span>
              <strong>{analytics?.top_loser?.ticker ?? "None"}</strong>
              <p className="loss">
                {analytics?.top_loser
                  ? formatPercent(analytics.top_loser.unrealized_gain_loss_percent)
                  : "+0.00%"}
              </p>
            </div>
          </div>
        </Card>
      </section>

      <Card title="Quick Actions">
        <div className="action-row">
          <Link className="button button--primary" to="/stocks">
            <Search size={16} aria-hidden="true" />
            <span>Search Stocks</span>
          </Link>
          <Link className="button button--secondary" to="/watchlist">
            <Star size={16} aria-hidden="true" />
            <span>View Watchlist</span>
          </Link>
          <Link className="button button--secondary" to="/portfolio">
            <WalletCards size={16} aria-hidden="true" />
            <span>View Portfolio</span>
          </Link>
        </div>
      </Card>
    </div>
  );
}
