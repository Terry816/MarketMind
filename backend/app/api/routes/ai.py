from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.security import get_current_user
from app.db.session import get_db
from app.models.stock import Stock
from app.models.user import User
from app.schemas.ai_summary import AiSummaryResponse
from app.services.ai_service import (
    generate_portfolio_summary,
    generate_stock_summary,
    get_latest_portfolio_summary,
    get_latest_stock_summary,
)

router = APIRouter()


def _get_stock(db: Session, ticker: str) -> Stock:
    stock = db.scalar(
        select(Stock)
        .options(selectinload(Stock.prices))
        .where(Stock.ticker == ticker.upper())
    )

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {ticker.upper()} not found",
        )

    return stock


@router.post("/stocks/{ticker}/summary", response_model=AiSummaryResponse)
def create_stock_summary(
    ticker: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> object:
    stock = _get_stock(db, ticker)
    return generate_stock_summary(db, current_user, stock)


@router.get("/stocks/{ticker}/summary", response_model=AiSummaryResponse)
def read_stock_summary(
    ticker: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> object:
    stock = _get_stock(db, ticker)
    summary = get_latest_stock_summary(db, current_user, stock)

    if summary is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No AI summary generated yet.",
        )

    return summary


@router.post("/portfolio/summary", response_model=AiSummaryResponse)
def create_portfolio_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> object:
    return generate_portfolio_summary(db, current_user)


@router.get("/portfolio/summary", response_model=AiSummaryResponse)
def read_portfolio_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> object:
    summary = get_latest_portfolio_summary(db, current_user)

    if summary is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No AI summary generated yet.",
        )

    return summary
