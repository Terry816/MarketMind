import { BrowserRouter, Route, Routes } from "react-router-dom";

import AppLayout from "../components/layout/AppLayout";
import AiResearchPage from "../pages/AiResearchPage";
import DashboardPage from "../pages/DashboardPage";
import HomePage from "../pages/HomePage";
import LoginPage from "../pages/LoginPage";
import PortfolioPage from "../pages/PortfolioPage";
import ProtectedRoute from "./ProtectedRoute";
import RegisterPage from "../pages/RegisterPage";
import StockDetailPage from "../pages/StockDetailPage";
import StockSearchPage from "../pages/StockSearchPage";
import WatchlistPage from "../pages/WatchlistPage";

export default function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppLayout />}>
          <Route index element={<HomePage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route element={<ProtectedRoute />}>
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/stocks" element={<StockSearchPage />} />
            <Route path="/stocks/:ticker" element={<StockDetailPage />} />
            <Route path="/watchlist" element={<WatchlistPage />} />
            <Route path="/portfolio" element={<PortfolioPage />} />
            <Route path="/ai-research" element={<AiResearchPage />} />
          </Route>
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
