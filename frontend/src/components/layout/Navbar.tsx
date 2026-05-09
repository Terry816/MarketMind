import {
  BarChart3,
  BrainCircuit,
  LayoutDashboard,
  LineChart,
  LogIn,
  LogOut,
  Search,
  Star,
  WalletCards,
} from "lucide-react";
import { NavLink, useNavigate } from "react-router-dom";

import { useAuthStore } from "../../stores/authStore";

const navItems = [
  { to: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { to: "/stocks", label: "Stocks", icon: Search },
  { to: "/watchlist", label: "Watchlist", icon: Star },
  { to: "/portfolio", label: "Portfolio", icon: WalletCards },
  { to: "/ai-research", label: "AI Research", icon: BrainCircuit },
];

export default function Navbar() {
  const accessToken = useAuthStore((state) => state.accessToken);
  const logout = useAuthStore((state) => state.logout);
  const user = useAuthStore((state) => state.user);
  const isAuthenticated = Boolean(accessToken && user);
  const navigate = useNavigate();

  function handleLogout() {
    logout();
    navigate("/login");
  }

  return (
    <header className="navbar">
      <NavLink className="navbar__brand" to="/" aria-label="MarketMind AI home">
        <span className="navbar__brand-mark">
          <LineChart size={18} aria-hidden="true" />
        </span>
        <span>MarketMind AI</span>
      </NavLink>

      <nav className="navbar__links" aria-label="Primary navigation">
        {(isAuthenticated ? navItems : navItems.slice(0, 1)).map((item) => {
          const Icon = item.icon;
          return (
            <NavLink
              key={item.to}
              className={({ isActive }) =>
                isActive ? "navbar__link navbar__link--active" : "navbar__link"
              }
              to={item.to}
            >
              <Icon size={16} aria-hidden="true" />
              <span>{item.label}</span>
            </NavLink>
          );
        })}
      </nav>

      <div className="navbar__actions">
        {isAuthenticated ? (
          <button className="navbar__login" onClick={handleLogout} type="button">
            <LogOut size={16} aria-hidden="true" />
            <span>Logout</span>
          </button>
        ) : (
          <>
            <NavLink className="navbar__login" to="/login">
              <LogIn size={16} aria-hidden="true" />
              <span>Login</span>
            </NavLink>
            <NavLink className="navbar__login" to="/register">
              <span>Register</span>
            </NavLink>
          </>
        )}
        <BarChart3 className="navbar__signal" size={20} aria-hidden="true" />
      </div>
    </header>
  );
}
