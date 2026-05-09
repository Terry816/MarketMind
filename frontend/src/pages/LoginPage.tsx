import Card from "../components/common/Card";

export default function LoginPage() {
  return (
    <div className="page page--narrow">
      <section className="page-header">
        <div>
          <p className="eyebrow">Authentication</p>
          <h1>Login</h1>
          <p className="page-header__summary">JWT authentication starts in Phase 2.</p>
        </div>
      </section>
      <Card title="Login coming soon">
        <p className="muted-text">The backend configuration already includes JWT settings.</p>
      </Card>
    </div>
  );
}
