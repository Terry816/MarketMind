from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

from app.models.portfolio import PortfolioHolding

FOUR_PLACES = Decimal("0.0001")
TWO_PLACES = Decimal("0.01")


def _decimal(value: object) -> Decimal:
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


def _money(value: object) -> float:
    decimal_value = _decimal(value)
    return float(decimal_value.quantize(TWO_PLACES, rounding=ROUND_HALF_UP))


def _percent(value: object) -> float:
    decimal_value = _decimal(value)
    return float(decimal_value.quantize(FOUR_PLACES, rounding=ROUND_HALF_UP))


def calculate_holding_metrics(holding: PortfolioHolding) -> dict[str, object]:
    stock = holding.stock
    shares = _decimal(holding.shares)
    average_cost = _decimal(holding.average_cost)
    current_price = _decimal(stock.current_price)

    total_cost = shares * average_cost
    current_value = shares * current_price
    gain_loss = current_value - total_cost
    gain_loss_percent = Decimal("0")

    if total_cost > 0:
        gain_loss_percent = (gain_loss / total_cost) * Decimal("100")

    return {
        "id": holding.id,
        "stock": stock,
        "shares": float(shares),
        "average_cost": _money(average_cost),
        "current_price": _money(current_price),
        "total_cost": _money(total_cost),
        "current_value": _money(current_value),
        "unrealized_gain_loss": _money(gain_loss),
        "unrealized_gain_loss_percent": _percent(gain_loss_percent),
        "created_at": holding.created_at,
        "updated_at": holding.updated_at,
    }


def calculate_portfolio_analytics(holdings: list[PortfolioHolding]) -> dict[str, object]:
    metrics = [calculate_holding_metrics(holding) for holding in holdings]

    total_invested = sum(_decimal(item["total_cost"]) for item in metrics)
    total_current_value = sum(_decimal(item["current_value"]) for item in metrics)
    total_gain_loss = total_current_value - total_invested
    total_gain_loss_percent = Decimal("0")

    if total_invested > 0:
        total_gain_loss_percent = (total_gain_loss / total_invested) * Decimal("100")

    allocation = []
    for item in metrics:
        stock = item["stock"]
        current_value = _decimal(item["current_value"])
        allocation_percent = Decimal("0")

        if total_current_value > 0:
            allocation_percent = (current_value / total_current_value) * Decimal("100")

        allocation.append(
            {
                "ticker": stock.ticker,
                "company_name": stock.company_name,
                "current_value": _money(current_value),
                "allocation_percent": _percent(allocation_percent),
            }
        )

    top_winner = _performance_item(max(metrics, key=lambda item: item["unrealized_gain_loss_percent"], default=None))
    top_loser = _performance_item(min(metrics, key=lambda item: item["unrealized_gain_loss_percent"], default=None))

    return {
        "total_invested": _money(total_invested),
        "total_current_value": _money(total_current_value),
        "total_unrealized_gain_loss": _money(total_gain_loss),
        "total_unrealized_gain_loss_percent": _percent(total_gain_loss_percent),
        "holdings_count": len(metrics),
        "allocation": allocation,
        "top_winner": top_winner,
        "top_loser": top_loser,
    }


def _performance_item(item: Optional[dict[str, object]]) -> Optional[dict[str, object]]:
    if item is None:
        return None

    stock = item["stock"]
    return {
        "ticker": stock.ticker,
        "company_name": stock.company_name,
        "unrealized_gain_loss": item["unrealized_gain_loss"],
        "unrealized_gain_loss_percent": item["unrealized_gain_loss_percent"],
    }
