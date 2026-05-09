import Card from "../components/common/Card";

export default function AiResearchPage() {
  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">LLM Insights</p>
          <h1>AI Research</h1>
          <p className="page-header__summary">Generated stock and portfolio summaries will be persisted here.</p>
        </div>
      </section>
      <Card title="AI summaries planned for Phase 3">
        <p className="muted-text">The app now has authenticated portfolio and watchlist data ready for future AI summaries.</p>
      </Card>
    </div>
  );
}
