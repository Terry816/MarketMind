import { Navigate, Outlet, useLocation } from "react-router-dom";

import LoadingSpinner from "../components/common/LoadingSpinner";
import { useAuthStore } from "../stores/authStore";

export default function ProtectedRoute() {
  const accessToken = useAuthStore((state) => state.accessToken);
  const isInitialized = useAuthStore((state) => state.isInitialized);
  const user = useAuthStore((state) => state.user);
  const location = useLocation();

  if (!isInitialized) {
    return (
      <div className="route-loading">
        <LoadingSpinner label="Checking session" />
      </div>
    );
  }

  if (!accessToken || !user) {
    return <Navigate replace state={{ from: location }} to="/login" />;
  }

  return <Outlet />;
}
