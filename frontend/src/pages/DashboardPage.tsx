import Card from "../components/common/Card";

export default function DashboardPage() {
  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Overview</p>
          <h1>Dashboard</h1>
          <p className="page-header__summary">Portfolio snapshots and market movement will land here.</p>
        </div>
      </section>
      <Card title="Dashboard coming soon">
        <p className="muted-text">Phase 2 starts with authentication before personalized dashboard data.</p>
      </Card>
    </div>
  );
}
