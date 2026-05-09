import Card from "../components/common/Card";

export default function RegisterPage() {
  return (
    <div className="page page--narrow">
      <section className="page-header">
        <div>
          <p className="eyebrow">Authentication</p>
          <h1>Create account</h1>
          <p className="page-header__summary">User registration will use the existing users table.</p>
        </div>
      </section>
      <Card title="Registration coming soon">
        <p className="muted-text">Phase 2 will add password hashing, JWT tokens, and protected routes.</p>
      </Card>
    </div>
  );
}
