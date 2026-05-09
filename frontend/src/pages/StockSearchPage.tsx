import Card from "../components/common/Card";

export default function StockSearchPage() {
  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Research</p>
          <h1>Stocks</h1>
          <p className="page-header__summary">Ticker search, fundamentals, and historical prices are planned.</p>
        </div>
      </section>
      <Card title="Stock search coming soon">
        <p className="muted-text">The route and service layer are ready for market data integration.</p>
      </Card>
    </div>
  );
}
