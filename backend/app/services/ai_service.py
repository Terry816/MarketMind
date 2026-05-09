from __future__ import annotations

from decimal import Decimal
from typing import Any, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.config import settings
from app.models.ai_summary import AiSummary
from app.models.portfolio import PortfolioHolding
from app.models.stock import Stock
from app.models.user import User
from app.services.portfolio_service import calculate_holding_metrics, calculate_portfolio_analytics

PROMPT_VERSION = "phase3-v1"


def _to_float(value: Any) -> float:
    if isinstance(value, Decimal):
        return float(value)
    if value is None:
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _percent_change(start: Optional[Decimal], end: Optional[Decimal]) -> Optional[float]:
    if start is None or end is None or start == 0:
        return None
    return float(((end - start) / start) * Decimal("100"))


def build_stock_snapshot(stock: Stock) -> dict[str, object]:
    prices = sorted(stock.prices, key=lambda price: price.date)
    latest_close = prices[-1].close if prices else stock.current_price

    return {
        "ticker": stock.ticker,
        "company_name": stock.company_name,
        "sector": stock.sector,
        "industry": stock.industry,
        "description": stock.description,
        "current_price": _to_float(stock.current_price),
        "previous_close": _to_float(stock.previous_close),
        "fifty_two_week_high": _to_float(stock.fifty_two_week_high),
        "fifty_two_week_low": _to_float(stock.fifty_two_week_low),
        "thirty_day_change_percent": _percent_change(prices[-30].close, latest_close) if len(prices) >= 30 else None,
        "ninety_day_change_percent": _percent_change(prices[-90].close, latest_close) if len(prices) >= 90 else None,
        "one_year_change_percent": _percent_change(prices[0].close, latest_close) if prices else None,
        "price_points": len(prices),
    }


def build_portfolio_snapshot(user: User, holdings: list[PortfolioHolding]) -> dict[str, object]:
    analytics = calculate_portfolio_analytics(holdings)
    holding_metrics = [calculate_holding_metrics(holding) for holding in holdings]

    return {
        "user_id": user.id,
        "analytics": analytics,
        "holdings": [
            {
                "ticker": item["stock"].ticker,
                "company_name": item["stock"].company_name,
                "sector": item["stock"].sector,
                "shares": item["shares"],
                "current_value": item["current_value"],
                "allocation_reference": next(
                    (
                        allocation
                        for allocation in analytics["allocation"]
                        if allocation["ticker"] == item["stock"].ticker
                    ),
                    None,
                ),
                "unrealized_gain_loss_percent": item["unrealized_gain_loss_percent"],
            }
            for item in holding_metrics
        ],
    }


def build_stock_prompt(snapshot: dict[str, object]) -> str:
    return (
        "You are an educational financial research assistant. Do not provide investment advice, "
        "buy/sell recommendations, price targets, or guarantees. Summarize this stock data with "
        "sections: Business Overview, Recent Price Trend, Key Risks, Bullish Factors, Bearish Factors, "
        f"Beginner-Friendly Summary.\n\nStock data:\n{snapshot}"
    )


def build_portfolio_prompt(snapshot: dict[str, object]) -> str:
    return (
        "You are an educational portfolio research assistant. Do not provide investment advice, "
        "buy/sell recommendations, price targets, or guarantees. Summarize this portfolio with "
        "sections: Portfolio Overview, Concentration Risk, Diversification Notes, Largest Contributors, "
        f"Potential Risks, Educational Summary.\n\nPortfolio data:\n{snapshot}"
    )


def _call_llm(prompt: str) -> tuple[str, str]:
    if not settings.OPENAI_API_KEY:
        return _fallback_summary(prompt), "local-template"

    try:
        from openai import OpenAI

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You write educational financial research summaries. Never provide personalized "
                        "financial advice or buy/sell instructions."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        content = response.choices[0].message.content or _fallback_summary(prompt)
        return content, settings.OPENAI_MODEL
    except Exception:
        return _fallback_summary(prompt), "local-template"


def _fallback_summary(prompt: str) -> str:
    if "Portfolio data" in prompt:
        return (
            "## Portfolio Overview\n"
            "This portfolio summary is generated from stored holdings and allocation data.\n\n"
            "## Concentration Risk\n"
            "Review whether one ticker or sector represents an outsized share of the portfolio.\n\n"
            "## Diversification Notes\n"
            "Compare allocation across tickers and sectors before drawing conclusions.\n\n"
            "## Largest Contributors\n"
            "Top winner and top loser fields identify historical unrealized performance in this mock portfolio.\n\n"
            "## Potential Risks\n"
            "Mock prices and historical data are educational only and may not reflect current market conditions.\n\n"
            "## Educational Summary\n"
            "Use this output as a research starting point, not as financial advice."
        )

    return (
        "## Business Overview\n"
        "This stock summary is generated from stored company profile and price data.\n\n"
        "## Recent Price Trend\n"
        "Review the recent performance fields and historical chart to understand direction and volatility.\n\n"
        "## Key Risks\n"
        "Company, sector, valuation, macroeconomic, and data-quality risks may affect interpretation.\n\n"
        "## Bullish Factors\n"
        "Positive historical momentum, durable business fundamentals, or sector strength may warrant further research.\n\n"
        "## Bearish Factors\n"
        "Drawdowns, weak fundamentals, concentration, or stale market data may warrant caution.\n\n"
        "## Beginner-Friendly Summary\n"
        "This is educational research context only, not investment advice."
    )


def generate_stock_summary(db: Session, user: User, stock: Stock) -> AiSummary:
    snapshot = build_stock_snapshot(stock)
    prompt = build_stock_prompt(snapshot)
    content, model = _call_llm(prompt)

    summary = AiSummary(
        user_id=user.id,
        stock_id=stock.id,
        summary_type="stock_summary",
        prompt_version=PROMPT_VERSION,
        model=model,
        content=content,
        input_snapshot=snapshot,
    )
    db.add(summary)
    db.commit()
    db.refresh(summary)

    return summary


def generate_portfolio_summary(db: Session, user: User) -> AiSummary:
    holdings = list(
        db.scalars(
            select(PortfolioHolding)
            .options(joinedload(PortfolioHolding.stock))
            .where(PortfolioHolding.user_id == user.id)
        ).all()
    )
    snapshot = build_portfolio_snapshot(user, holdings)
    prompt = build_portfolio_prompt(snapshot)
    content, model = _call_llm(prompt)

    summary = AiSummary(
        user_id=user.id,
        stock_id=None,
        summary_type="portfolio_summary",
        prompt_version=PROMPT_VERSION,
        model=model,
        content=content,
        input_snapshot=snapshot,
    )
    db.add(summary)
    db.commit()
    db.refresh(summary)

    return summary


def get_latest_stock_summary(db: Session, user: User, stock: Stock) -> Optional[AiSummary]:
    return db.scalar(
        select(AiSummary)
        .where(
            AiSummary.user_id == user.id,
            AiSummary.stock_id == stock.id,
            AiSummary.summary_type == "stock_summary",
        )
        .order_by(AiSummary.created_at.desc())
    )


def get_latest_portfolio_summary(db: Session, user: User) -> Optional[AiSummary]:
    return db.scalar(
        select(AiSummary)
        .where(
            AiSummary.user_id == user.id,
            AiSummary.stock_id.is_(None),
            AiSummary.summary_type == "portfolio_summary",
        )
        .order_by(AiSummary.created_at.desc())
    )
