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
      <Card title="AI summaries coming soon">
        <p className="muted-text">The ai_summaries table is prepared for prompt versioning and auditability.</p>
      </Card>
    </div>
  );
}
