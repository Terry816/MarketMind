import { FormEvent, useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { useMutation } from "@tanstack/react-query";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import { loginUser } from "../services/authService";
import { useAuthStore } from "../stores/authStore";
import { getApiErrorMessage } from "../utils/formatters";

export default function LoginPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const login = useAuthStore((state) => state.login);
  const [error, setError] = useState<string | null>(null);
  const [form, setForm] = useState({ email: "", password: "" });
  const successMessage = typeof location.state?.message === "string" ? location.state.message : null;

  const loginMutation = useMutation({
    mutationFn: loginUser,
    onError: (mutationError) => {
      setError(getApiErrorMessage(mutationError, "Invalid email or password."));
    },
    onSuccess: (data) => {
      login(data.access_token, data.user);
      navigate("/dashboard");
    },
  });

  function updateField(field: keyof typeof form, value: string) {
    setError(null);
    setForm((current) => ({ ...current, [field]: value }));
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!form.email || !form.password) {
      setError("Email and password are required.");
      return;
    }

    loginMutation.mutate(form);
  }

  return (
    <div className="page page--narrow">
      <section className="page-header">
        <div>
          <p className="eyebrow">Authentication</p>
          <h1>Login</h1>
          <p className="page-header__summary">Access your watchlist, portfolio, and dashboard.</p>
        </div>
      </section>
      <Card title="Log in to MarketMind AI">
        <form className="form-stack" onSubmit={handleSubmit}>
          {successMessage ? <div className="success-message">{successMessage}</div> : null}
          {error ? <ErrorMessage message={error} /> : null}
          <label className="field">
            <span>Email</span>
            <input
              autoComplete="email"
              inputMode="email"
              onChange={(event) => updateField("email", event.target.value)}
              type="text"
              value={form.email}
            />
          </label>
          <label className="field">
            <span>Password</span>
            <input
              autoComplete="current-password"
              onChange={(event) => updateField("password", event.target.value)}
              type="password"
              value={form.password}
            />
          </label>
          <Button disabled={loginMutation.isPending} type="submit">
            {loginMutation.isPending ? "Logging in" : "Login"}
          </Button>
          <p className="form-note">
            New to MarketMind? <Link to="/register">Create an account</Link>
          </p>
        </form>
      </Card>
    </div>
  );
}
