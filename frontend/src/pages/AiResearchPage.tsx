import { FormEvent, useEffect, useState } from "react";
import { Brain, FileSearch, RefreshCw } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import {
  useGeneratePortfolioSummary,
  useGenerateStockSummary,
  useLatestPortfolioSummary,
  useLatestStockSummary,
} from "../hooks/useAi";
import type { AiSummary } from "../types/ai";
import { formatDateTime, getApiErrorMessage } from "../utils/formatters";

function SummaryPanel({ summary }: { summary: AiSummary }) {
  const lines = summary.content.split("\n");

  return (
    <div className="summary-panel">
      <div className="summary-panel__meta">
        <span>{summary.model ?? "local-template"}</span>
        <span>{formatDateTime(summary.created_at)}</span>
      </div>
      <div className="summary-content">
        {lines.map((line, index) => {
          if (line.startsWith("## ")) {
            return <h3 key={`${line}-${index}`}>{line.replace("## ", "")}</h3>;
          }

          if (!line.trim()) {
            return <div aria-hidden="true" className="summary-gap" key={`gap-${index}`} />;
          }

          return <p key={`${line}-${index}`}>{line}</p>;
        })}
      </div>
    </div>
  );
}

export default function AiResearchPage() {
  const [ticker, setTicker] = useState("");
  const [latestTicker, setLatestTicker] = useState<string | null>(null);
  const [stockSummary, setStockSummary] = useState<AiSummary | null>(null);
  const [portfolioSummary, setPortfolioSummary] = useState<AiSummary | null>(null);
  const [error, setError] = useState<string | null>(null);
  const latestStockSummaryQuery = useLatestStockSummary(latestTicker);
  const latestPortfolioSummaryQuery = useLatestPortfolioSummary();
  const generateStockSummaryMutation = useGenerateStockSummary();
  const generatePortfolioSummaryMutation = useGeneratePortfolioSummary();

  useEffect(() => {
    if (latestStockSummaryQuery.data) {
      setStockSummary(latestStockSummaryQuery.data);
    }
  }, [latestStockSummaryQuery.data]);

  useEffect(() => {
    if (latestPortfolioSummaryQuery.data) {
      setPortfolioSummary(latestPortfolioSummaryQuery.data);
    }
  }, [latestPortfolioSummaryQuery.data]);

  function normalizedTicker() {
    return ticker.trim().toUpperCase();
  }

  function handleGenerateStockSummary(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const selectedTicker = normalizedTicker();
    setError(null);

    if (!selectedTicker) {
      setError("Ticker is required.");
      return;
    }

    generateStockSummaryMutation.mutate(selectedTicker, {
      onError: (mutationError) =>
        setError(getApiErrorMessage(mutationError, "Unable to generate stock summary.")),
      onSuccess: (summary) => {
        setLatestTicker(selectedTicker);
        setStockSummary(summary);
      },
    });
  }

  function handleLoadLatestStockSummary() {
    const selectedTicker = normalizedTicker();
    setError(null);

    if (!selectedTicker) {
      setError("Ticker is required.");
      return;
    }

    setLatestTicker(selectedTicker);
  }

  function handleGeneratePortfolioSummary() {
    setError(null);
    generatePortfolioSummaryMutation.mutate(undefined, {
      onError: (mutationError) =>
        setError(getApiErrorMessage(mutationError, "Unable to generate portfolio summary.")),
      onSuccess: (summary) => setPortfolioSummary(summary),
    });
  }

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">LLM Insights</p>
          <h1>AI Research</h1>
          <p className="page-header__summary">
            Generate educational summaries from stored market data and portfolio analytics.
          </p>
        </div>
      </section>

      <Card>
        <p className="disclaimer">
          MarketMind AI provides educational research summaries only. It does not provide financial advice, investment recommendations, or trading instructions.
        </p>
      </Card>

      {error ? <ErrorMessage message={error} /> : null}

      <section className="ai-grid">
        <Card title="Stock Summary Generator">
          <form className="ai-form" onSubmit={handleGenerateStockSummary}>
            <label className="field">
              <span>Ticker</span>
              <input
                onChange={(event) => setTicker(event.target.value)}
                placeholder="AAPL"
                value={ticker}
              />
            </label>
            <div className="action-row">
              <Button
                disabled={generateStockSummaryMutation.isPending}
                icon={<Brain size={16} aria-hidden="true" />}
                type="submit"
              >
                Generate Stock Summary
              </Button>
              <Button
                disabled={latestStockSummaryQuery.isFetching}
                icon={<FileSearch size={16} aria-hidden="true" />}
                onClick={handleLoadLatestStockSummary}
                variant="secondary"
              >
                Load Latest
              </Button>
            </div>
          </form>

          {generateStockSummaryMutation.isPending ? (
            <LoadingSpinner label="Analyzing stock profile, historical prices, and risk factors" />
          ) : null}
          {latestStockSummaryQuery.isFetching ? <LoadingSpinner label="Loading latest stock summary" /> : null}
          {stockSummary ? (
            <SummaryPanel summary={stockSummary} />
          ) : (
            <p className="muted-text">Generate or load a stock summary after importing market data.</p>
          )}
        </Card>

        <Card title="Portfolio Summary Generator">
          <div className="action-row">
            <Button
              disabled={generatePortfolioSummaryMutation.isPending}
              icon={<RefreshCw size={16} aria-hidden="true" />}
              onClick={handleGeneratePortfolioSummary}
            >
              Generate Portfolio Summary
            </Button>
          </div>

          {generatePortfolioSummaryMutation.isPending ? (
            <LoadingSpinner label="Analyzing portfolio allocation and risk exposure" />
          ) : null}
          {portfolioSummary ? (
            <SummaryPanel summary={portfolioSummary} />
          ) : (
            <p className="muted-text">Portfolio summaries appear after you add holdings and generate an analysis.</p>
          )}
        </Card>
      </section>
    </div>
  );
}
