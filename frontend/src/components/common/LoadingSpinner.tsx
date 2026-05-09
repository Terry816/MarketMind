interface LoadingSpinnerProps {
  label?: string;
}

export default function LoadingSpinner({ label = "Loading" }: LoadingSpinnerProps) {
  return (
    <span className="loading-spinner" role="status" aria-label={label}>
      <span className="loading-spinner__dot" />
      <span className="loading-spinner__dot" />
      <span className="loading-spinner__dot" />
    </span>
  );
}
