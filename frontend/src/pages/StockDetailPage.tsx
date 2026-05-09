import { useParams } from "react-router-dom";

import Card from "../components/common/Card";

export default function StockDetailPage() {
  const { ticker } = useParams();

  return (
    <div className="page">
      <section className="page-header">
        <div>
          <p className="eyebrow">Stock Detail</p>
          <h1>{ticker?.toUpperCase() ?? "Ticker"}</h1>
          <p className="page-header__summary">Company fundamentals and price history will render here.</p>
        </div>
      </section>
      <Card title="Stock detail coming soon">
        <p className="muted-text">This page is reserved for the stock profile workflow.</p>
      </Card>
    </div>
  );
}
