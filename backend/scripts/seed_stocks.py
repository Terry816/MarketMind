from __future__ import annotations

from decimal import Decimal
from pathlib import Path
import sys

from sqlalchemy import select

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from app.db.database import SessionLocal  # noqa: E402
from app.models.stock import Stock  # noqa: E402


STARTER_STOCKS = [
    {
        "ticker": "AAPL",
        "company_name": "Apple Inc.",
        "exchange": "NASDAQ",
        "sector": "Technology",
        "industry": "Consumer Electronics",
        "description": "Apple designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and services.",
        "current_price": Decimal("190.00"),
    },
    {
        "ticker": "MSFT",
        "company_name": "Microsoft Corporation",
        "exchange": "NASDAQ",
        "sector": "Technology",
        "industry": "Software Infrastructure",
        "description": "Microsoft develops cloud services, productivity software, operating systems, gaming platforms, and enterprise solutions.",
        "current_price": Decimal("420.00"),
    },
    {
        "ticker": "GOOGL",
        "company_name": "Alphabet Inc.",
        "exchange": "NASDAQ",
        "sector": "Communication Services",
        "industry": "Internet Content & Information",
        "description": "Alphabet operates Google Search, YouTube, Android, Google Cloud, and a portfolio of digital advertising products.",
        "current_price": Decimal("170.00"),
    },
    {
        "ticker": "AMZN",
        "company_name": "Amazon.com Inc.",
        "exchange": "NASDAQ",
        "sector": "Consumer Cyclical",
        "industry": "Internet Retail",
        "description": "Amazon operates ecommerce marketplaces, logistics networks, subscription services, advertising, and AWS cloud infrastructure.",
        "current_price": Decimal("185.00"),
    },
    {
        "ticker": "NVDA",
        "company_name": "NVIDIA Corporation",
        "exchange": "NASDAQ",
        "sector": "Technology",
        "industry": "Semiconductors",
        "description": "NVIDIA designs GPUs, accelerated computing platforms, networking products, and AI infrastructure software.",
        "current_price": Decimal("900.00"),
    },
    {
        "ticker": "META",
        "company_name": "Meta Platforms Inc.",
        "exchange": "NASDAQ",
        "sector": "Communication Services",
        "industry": "Internet Content & Information",
        "description": "Meta operates social platforms including Facebook, Instagram, WhatsApp, Messenger, and Reality Labs.",
        "current_price": Decimal("480.00"),
    },
    {
        "ticker": "TSLA",
        "company_name": "Tesla Inc.",
        "exchange": "NASDAQ",
        "sector": "Consumer Cyclical",
        "industry": "Auto Manufacturers",
        "description": "Tesla designs electric vehicles, battery energy storage systems, solar products, and related software services.",
        "current_price": Decimal("180.00"),
    },
    {
        "ticker": "NFLX",
        "company_name": "Netflix Inc.",
        "exchange": "NASDAQ",
        "sector": "Communication Services",
        "industry": "Entertainment",
        "description": "Netflix provides streaming entertainment services with a global library of original and licensed content.",
        "current_price": Decimal("610.00"),
    },
    {
        "ticker": "JPM",
        "company_name": "JPMorgan Chase & Co.",
        "exchange": "NYSE",
        "sector": "Financial Services",
        "industry": "Banks - Diversified",
        "description": "JPMorgan Chase provides investment banking, consumer banking, commercial banking, and asset management services.",
        "current_price": Decimal("205.00"),
    },
    {
        "ticker": "V",
        "company_name": "Visa Inc.",
        "exchange": "NYSE",
        "sector": "Financial Services",
        "industry": "Credit Services",
        "description": "Visa operates a global payments network that enables digital transactions among consumers, merchants, and banks.",
        "current_price": Decimal("275.00"),
    },
    {
        "ticker": "MA",
        "company_name": "Mastercard Inc.",
        "exchange": "NYSE",
        "sector": "Financial Services",
        "industry": "Credit Services",
        "description": "Mastercard operates payment processing networks and provides transaction services for financial institutions and merchants.",
        "current_price": Decimal("455.00"),
    },
    {
        "ticker": "DIS",
        "company_name": "Walt Disney Company",
        "exchange": "NYSE",
        "sector": "Communication Services",
        "industry": "Entertainment",
        "description": "Disney operates media networks, streaming services, film studios, theme parks, resorts, and consumer products.",
        "current_price": Decimal("110.00"),
    },
    {
        "ticker": "KO",
        "company_name": "Coca-Cola Company",
        "exchange": "NYSE",
        "sector": "Consumer Defensive",
        "industry": "Beverages - Non-Alcoholic",
        "description": "Coca-Cola produces and licenses nonalcoholic beverage brands distributed through a global bottling system.",
        "current_price": Decimal("62.00"),
    },
    {
        "ticker": "PEP",
        "company_name": "PepsiCo Inc.",
        "exchange": "NASDAQ",
        "sector": "Consumer Defensive",
        "industry": "Beverages - Non-Alcoholic",
        "description": "PepsiCo produces beverages, convenient foods, and snack brands sold in more than 200 countries and territories.",
        "current_price": Decimal("175.00"),
    },
    {
        "ticker": "COST",
        "company_name": "Costco Wholesale Corporation",
        "exchange": "NASDAQ",
        "sector": "Consumer Defensive",
        "industry": "Discount Stores",
        "description": "Costco operates membership warehouses offering branded and private-label products across merchandise categories.",
        "current_price": Decimal("790.00"),
    },
]


def seed_stocks() -> None:
    with SessionLocal() as db:
        for payload in STARTER_STOCKS:
            stock = db.scalar(select(Stock).where(Stock.ticker == payload["ticker"]))

            if stock is None:
                stock = Stock(**payload)
                db.add(stock)
                continue

            for key, value in payload.items():
                setattr(stock, key, value)

        db.commit()


if __name__ == "__main__":
    seed_stocks()
    print(f"Seeded {len(STARTER_STOCKS)} stocks.")
