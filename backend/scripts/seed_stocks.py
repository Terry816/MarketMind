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
    {
        "ticker": "WMT",
        "company_name": "Walmart Inc.",
        "exchange": "NYSE",
        "sector": "Consumer Defensive",
        "industry": "Discount Stores",
        "description": "Walmart operates retail stores, ecommerce marketplaces, grocery services, and membership programs globally.",
        "current_price": Decimal("68.00"),
    },
    {
        "ticker": "HD",
        "company_name": "Home Depot Inc.",
        "exchange": "NYSE",
        "sector": "Consumer Cyclical",
        "industry": "Home Improvement Retail",
        "description": "Home Depot sells building materials, home improvement products, lawn and garden products, and related services.",
        "current_price": Decimal("350.00"),
    },
    {
        "ticker": "UNH",
        "company_name": "UnitedHealth Group Incorporated",
        "exchange": "NYSE",
        "sector": "Healthcare",
        "industry": "Healthcare Plans",
        "description": "UnitedHealth Group provides healthcare benefits, health services, pharmacy care services, and data analytics.",
        "current_price": Decimal("510.00"),
    },
    {
        "ticker": "LLY",
        "company_name": "Eli Lilly and Company",
        "exchange": "NYSE",
        "sector": "Healthcare",
        "industry": "Drug Manufacturers - General",
        "description": "Eli Lilly develops and markets medicines across diabetes, oncology, immunology, neuroscience, and obesity care.",
        "current_price": Decimal("760.00"),
    },
    {
        "ticker": "AVGO",
        "company_name": "Broadcom Inc.",
        "exchange": "NASDAQ",
        "sector": "Technology",
        "industry": "Semiconductors",
        "description": "Broadcom designs semiconductor and infrastructure software products for networking, broadband, storage, and enterprise markets.",
        "current_price": Decimal("1380.00"),
    },
    {
        "ticker": "AMD",
        "company_name": "Advanced Micro Devices Inc.",
        "exchange": "NASDAQ",
        "sector": "Technology",
        "industry": "Semiconductors",
        "description": "AMD designs CPUs, GPUs, adaptive computing products, and data center acceleration technologies.",
        "current_price": Decimal("160.00"),
    },
    {
        "ticker": "CRM",
        "company_name": "Salesforce Inc.",
        "exchange": "NYSE",
        "sector": "Technology",
        "industry": "Software - Application",
        "description": "Salesforce provides cloud-based customer relationship management, analytics, integration, and collaboration software.",
        "current_price": Decimal("285.00"),
    },
    {
        "ticker": "ORCL",
        "company_name": "Oracle Corporation",
        "exchange": "NYSE",
        "sector": "Technology",
        "industry": "Software - Infrastructure",
        "description": "Oracle provides cloud infrastructure, database products, enterprise software applications, and related services.",
        "current_price": Decimal("125.00"),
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
