import { Activity, Database, RefreshCw, Server, Waypoints } from "lucide-react";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import LoadingSpinner from "../components/common/LoadingSpinner";
import { useHealthCheck } from "../hooks/useHealthCheck";

export default function HomePage() {
  const { data, error, isLoading, refetch } = useHealthCheck();

  const apiStatus = data?.status === "ok" ? "Connected" : "Checking";
  const databaseStatus = data?.database === "connected" ? "Connected" : "Checking";

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Project Foundation</p>
          <h1>MarketMind AI</h1>
          <p className="page-header__summary">
            Full-stack investment research and portfolio analytics platform.
          </p>
        </div>
        <Button
          icon={<RefreshCw size={16} aria-hidden="true" />}
          onClick={() => void refetch()}
          variant="secondary"
        >
          Refresh status
        </Button>
      </section>

      {error ? <ErrorMessage message={error} /> : null}

      <section className="status-grid" aria-label="System status">
        <Card className="status-card">
          <span className="status-card__icon">
            <Server size={20} aria-hidden="true" />
          </span>
          <div>
            <p className="status-card__label">API Status</p>
            <strong>{isLoading ? <LoadingSpinner label="Checking API" /> : apiStatus}</strong>
          </div>
        </Card>

        <Card className="status-card">
          <span className="status-card__icon status-card__icon--database">
            <Database size={20} aria-hidden="true" />
          </span>
          <div>
            <p className="status-card__label">Database</p>
            <strong>{isLoading ? <LoadingSpinner label="Checking database" /> : databaseStatus}</strong>
          </div>
        </Card>

        <Card className="status-card">
          <span className="status-card__icon status-card__icon--version">
            <Activity size={20} aria-hidden="true" />
          </span>
          <div>
            <p className="status-card__label">Backend Version</p>
            <strong>{data?.version ?? "0.1.0"}</strong>
          </div>
        </Card>
      </section>

      <section className="content-grid">
        <Card title="Architecture">
          <div className="architecture-flow">
            <span>React + TypeScript</span>
            <Waypoints size={18} aria-hidden="true" />
            <span>FastAPI</span>
            <Waypoints size={18} aria-hidden="true" />
            <span>PostgreSQL</span>
          </div>
        </Card>

        <Card title="Phase 1 Scope">
          <ul className="feature-list">
            <li>Modular backend route, model, schema, service, and database layers</li>
            <li>Initial relational schema for users, stocks, prices, portfolios, watchlists, and AI summaries</li>
            <li>React Router app shell with typed API services and page placeholders</li>
            <li>Docker Compose PostgreSQL and Alembic migration foundation</li>
          </ul>
        </Card>
      </section>
    </div>
  );
}
