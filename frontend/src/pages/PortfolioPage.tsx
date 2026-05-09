import Card from "../components/common/Card";

export default function PortfolioPage() {
  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Holdings</p>
          <h1>Portfolio</h1>
          <p className="page-header__summary">Mock holdings, allocation, and risk analytics will appear here.</p>
        </div>
      </section>
      <Card title="Portfolio analytics coming soon">
        <p className="muted-text">The schema supports holdings, shares, average cost, and future analytics.</p>
      </Card>
    </div>
  );
}
