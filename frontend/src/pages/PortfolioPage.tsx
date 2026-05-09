import { FormEvent, useState } from "react";
import { Pie, PieChart, Cell, ResponsiveContainer, Tooltip } from "recharts";
import { Plus, Save, Trash2, X } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import {
  useAddPortfolioHolding,
  useDeletePortfolioHolding,
  usePortfolioAnalytics,
  usePortfolioHoldings,
  useUpdatePortfolioHolding,
} from "../hooks/usePortfolio";
import type { PortfolioHolding } from "../types/portfolio";
import { formatCurrency, formatGainLoss, formatPercent, getApiErrorMessage } from "../utils/formatters";

const CHART_COLORS = ["#136f63", "#d5a642", "#356d9b", "#8a5b16", "#6b7280", "#b45309"];

export default function PortfolioPage() {
  const holdingsQuery = usePortfolioHoldings();
  const analyticsQuery = usePortfolioAnalytics();
  const addHoldingMutation = useAddPortfolioHolding();
  const updateHoldingMutation = useUpdatePortfolioHolding();
  const deleteHoldingMutation = useDeletePortfolioHolding();
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editForm, setEditForm] = useState({ averageCost: "", shares: "" });
  const [form, setForm] = useState({ averageCost: "", shares: "", ticker: "" });
  const holdings = holdingsQuery.data ?? [];
  const analytics = analyticsQuery.data;

  function clearFeedback() {
    setMessage(null);
    setError(null);
  }

  function handleAddHolding(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    clearFeedback();

    const shares = Number(form.shares);
    const averageCost = Number(form.averageCost);

    if (!form.ticker || shares <= 0 || averageCost <= 0) {
      setError("Ticker, shares, and average cost are required.");
      return;
    }

    addHoldingMutation.mutate(
      {
        average_cost: averageCost,
        shares,
        ticker: form.ticker.toUpperCase(),
      },
      {
        onError: (mutationError) => {
          setError(getApiErrorMessage(mutationError, "Unable to add holding."));
        },
        onSuccess: () => {
          setForm({ averageCost: "", shares: "", ticker: "" });
          setMessage("Holding added.");
        },
      },
    );
  }

  function startEditing(holding: PortfolioHolding) {
    clearFeedback();
    setEditingId(holding.id);
    setEditForm({
      averageCost: String(holding.average_cost),
      shares: String(holding.shares),
    });
  }

  function cancelEditing() {
    setEditingId(null);
    setEditForm({ averageCost: "", shares: "" });
  }

  function saveEditing(holdingId: number) {
    clearFeedback();
    const shares = Number(editForm.shares);
    const averageCost = Number(editForm.averageCost);

    if (shares <= 0 || averageCost <= 0) {
      setError("Shares and average cost must be greater than zero.");
      return;
    }

    updateHoldingMutation.mutate(
      {
        holdingId,
        payload: { average_cost: averageCost, shares },
      },
      {
        onError: (mutationError) => {
          setError(getApiErrorMessage(mutationError, "Unable to update holding."));
        },
        onSuccess: () => {
          cancelEditing();
          setMessage("Holding updated.");
        },
      },
    );
  }

  function handleDelete(holding: PortfolioHolding) {
    clearFeedback();

    if (!window.confirm(`Are you sure you want to remove ${holding.stock.ticker} from your portfolio?`)) {
      return;
    }

    deleteHoldingMutation.mutate(holding.id, {
      onError: (mutationError) => {
        setError(getApiErrorMessage(mutationError, "Unable to delete holding."));
      },
      onSuccess: () => {
        setMessage(`${holding.stock.ticker} removed from portfolio.`);
      },
    });
  }

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Holdings</p>
          <h1>Mock Portfolio</h1>
          <p className="page-header__summary">Track your holdings and understand your exposure.</p>
        </div>
      </section>

      {message ? <div className="success-message">{message}</div> : null}
      {error ? <ErrorMessage message={error} /> : null}

      <Card title="Add Holding">
        <form className="holding-form" onSubmit={handleAddHolding}>
          <label className="field">
            <span>Ticker</span>
            <input
              onChange={(event) => setForm((current) => ({ ...current, ticker: event.target.value }))}
              placeholder="AAPL"
              value={form.ticker}
            />
          </label>
          <label className="field">
            <span>Shares</span>
            <input
              inputMode="decimal"
              onChange={(event) => setForm((current) => ({ ...current, shares: event.target.value }))}
              placeholder="10"
              type="text"
              value={form.shares}
            />
          </label>
          <label className="field">
            <span>Average Cost</span>
            <input
              inputMode="decimal"
              onChange={(event) => setForm((current) => ({ ...current, averageCost: event.target.value }))}
              placeholder="175"
              type="text"
              value={form.averageCost}
            />
          </label>
          <Button icon={<Plus size={16} aria-hidden="true" />} type="submit">
            Add Holding
          </Button>
        </form>
      </Card>

      <section className="metric-grid">
        <Card className="metric-card">
          <span>Total Invested</span>
          <strong>{formatCurrency(analytics?.total_invested ?? 0)}</strong>
        </Card>
        <Card className="metric-card">
          <span>Current Value</span>
          <strong>{formatCurrency(analytics?.total_current_value ?? 0)}</strong>
        </Card>
        <Card className="metric-card">
          <span>Unrealized Gain/Loss</span>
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

      <section className="portfolio-grid">
        <Card className="table-card" title="Holdings">
          {holdingsQuery.isLoading ? <LoadingSpinner label="Loading holdings" /> : null}
          {holdings.length === 0 && !holdingsQuery.isLoading ? (
            <p className="muted-text">No holdings yet. Add a ticker to start tracking your portfolio.</p>
          ) : (
            <div className="table-scroll">
              <table className="holdings-table">
                <thead>
                  <tr>
                    <th>Ticker</th>
                    <th>Company</th>
                    <th>Shares</th>
                    <th>Average Cost</th>
                    <th>Current Price</th>
                    <th>Total Cost</th>
                    <th>Current Value</th>
                    <th>Gain/Loss</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {holdings.map((holding) => (
                    <tr key={holding.id}>
                      <td>
                        <strong>{holding.stock.ticker}</strong>
                      </td>
                      <td>{holding.stock.company_name}</td>
                      <td>
                        {editingId === holding.id ? (
                          <input
                            className="table-input"
                            inputMode="decimal"
                            onChange={(event) =>
                              setEditForm((current) => ({ ...current, shares: event.target.value }))
                            }
                            type="text"
                            value={editForm.shares}
                          />
                        ) : (
                          holding.shares
                        )}
                      </td>
                      <td>
                        {editingId === holding.id ? (
                          <input
                            className="table-input"
                            inputMode="decimal"
                            onChange={(event) =>
                              setEditForm((current) => ({ ...current, averageCost: event.target.value }))
                            }
                            type="text"
                            value={editForm.averageCost}
                          />
                        ) : (
                          formatCurrency(holding.average_cost)
                        )}
                      </td>
                      <td>{formatCurrency(holding.current_price)}</td>
                      <td>{formatCurrency(holding.total_cost)}</td>
                      <td>{formatCurrency(holding.current_value)}</td>
                      <td className={holding.unrealized_gain_loss >= 0 ? "gain" : "loss"}>
                        {formatGainLoss(holding.unrealized_gain_loss)} (
                        {formatPercent(holding.unrealized_gain_loss_percent)})
                      </td>
                      <td>
                        {editingId === holding.id ? (
                          <div className="table-actions">
                            <Button
                              icon={<Save size={14} aria-hidden="true" />}
                              onClick={() => saveEditing(holding.id)}
                              variant="secondary"
                            >
                              Save
                            </Button>
                            <Button
                              icon={<X size={14} aria-hidden="true" />}
                              onClick={cancelEditing}
                              variant="ghost"
                            >
                              Cancel
                            </Button>
                          </div>
                        ) : (
                          <div className="table-actions">
                            <Button onClick={() => startEditing(holding)} variant="secondary">
                              Edit
                            </Button>
                            <Button
                              icon={<Trash2 size={14} aria-hidden="true" />}
                              onClick={() => handleDelete(holding)}
                              variant="ghost"
                            >
                              Delete
                            </Button>
                          </div>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </Card>

        <Card title="Allocation">
          {analyticsQuery.isLoading ? <LoadingSpinner label="Loading allocation" /> : null}
          {analytics?.allocation.length ? (
            <div className="chart-box">
              <ResponsiveContainer height={280} width="100%">
                <PieChart>
                  <Pie
                    data={analytics.allocation}
                    dataKey="allocation_percent"
                    innerRadius={56}
                    nameKey="ticker"
                    outerRadius={92}
                    paddingAngle={2}
                  >
                    {analytics.allocation.map((item, index) => (
                      <Cell fill={CHART_COLORS[index % CHART_COLORS.length]} key={item.ticker} />
                    ))}
                  </Pie>
                  <Tooltip
                    formatter={(value, name) => [`${Number(value).toFixed(2)}%`, String(name)]}
                  />
                </PieChart>
              </ResponsiveContainer>
              <div className="allocation-list">
                {analytics.allocation.map((item, index) => (
                  <div className="allocation-row" key={item.ticker}>
                    <span style={{ background: CHART_COLORS[index % CHART_COLORS.length] }} />
                    <strong>{item.ticker}</strong>
                    <em>{formatPercent(item.allocation_percent)}</em>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <p className="muted-text">Allocation appears after you add holdings.</p>
          )}
        </Card>
      </section>
    </div>
  );
}
