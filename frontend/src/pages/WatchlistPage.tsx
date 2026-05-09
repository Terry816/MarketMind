import Card from "../components/common/Card";

export default function WatchlistPage() {
  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Saved Research</p>
          <h1>Watchlist</h1>
          <p className="page-header__summary">Saved tickers will be tied to authenticated users.</p>
        </div>
      </section>
      <Card title="Watchlist coming soon">
        <p className="muted-text">The database model is ready for user-specific saved stocks.</p>
      </Card>
    </div>
  );
}
