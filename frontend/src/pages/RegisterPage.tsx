import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useMutation } from "@tanstack/react-query";

import Button from "../components/common/Button";
import Card from "../components/common/Card";
import ErrorMessage from "../components/common/ErrorMessage";
import { registerUser } from "../services/authService";
import { getApiErrorMessage } from "../utils/formatters";

export default function RegisterPage() {
  const navigate = useNavigate();
  const [error, setError] = useState<string | null>(null);
  const [form, setForm] = useState({
    confirmPassword: "",
    email: "",
    firstName: "",
    lastName: "",
    password: "",
  });

  const registerMutation = useMutation({
    mutationFn: registerUser,
    onError: (mutationError) => {
      setError(getApiErrorMessage(mutationError, "Unable to create account."));
    },
    onSuccess: () => {
      navigate("/login", { state: { message: "Account created. Please log in." } });
    },
  });

  function updateField(field: keyof typeof form, value: string) {
    setError(null);
    setForm((current) => ({ ...current, [field]: value }));
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!form.firstName || !form.lastName || !form.email || !form.password || !form.confirmPassword) {
      setError("All fields are required.");
      return;
    }

    if (form.password !== form.confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    registerMutation.mutate({
      email: form.email,
      first_name: form.firstName,
      last_name: form.lastName,
      password: form.password,
    });
  }

  return (
    <div className="page page--narrow">
      <section className="page-header">
        <div>
          <p className="eyebrow">Authentication</p>
          <h1>Create account</h1>
          <p className="page-header__summary">Track your portfolio and research stocks in one place.</p>
        </div>
      </section>
      <Card title="Create your MarketMind account">
        <form className="form-stack" onSubmit={handleSubmit}>
          {error ? <ErrorMessage message={error} /> : null}
          <div className="form-grid form-grid--two">
            <label className="field">
              <span>First name</span>
              <input
                autoComplete="given-name"
                onChange={(event) => updateField("firstName", event.target.value)}
                value={form.firstName}
              />
            </label>
            <label className="field">
              <span>Last name</span>
              <input
                autoComplete="family-name"
                onChange={(event) => updateField("lastName", event.target.value)}
                value={form.lastName}
              />
            </label>
          </div>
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
              autoComplete="new-password"
              onChange={(event) => updateField("password", event.target.value)}
              type="password"
              value={form.password}
            />
          </label>
          <label className="field">
            <span>Confirm password</span>
            <input
              autoComplete="new-password"
              onChange={(event) => updateField("confirmPassword", event.target.value)}
              type="password"
              value={form.confirmPassword}
            />
          </label>
          <Button disabled={registerMutation.isPending} type="submit">
            {registerMutation.isPending ? "Creating account" : "Create Account"}
          </Button>
          <p className="form-note">
            Already have an account? <Link to="/login">Log in</Link>
          </p>
        </form>
      </Card>
    </div>
  );
}
