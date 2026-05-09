from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.stock import Stock
from app.schemas.stock import StockResponse, StockSearchResponse

router = APIRouter()


@router.get("/search", response_model=list[StockSearchResponse])
def search_stocks(
    query: str = Query(min_length=1, max_length=100),
    limit: int = Query(default=20, ge=1, le=50),
    db: Session = Depends(get_db),
) -> list[Stock]:
    normalized_query = query.strip()
    search_pattern = f"%{normalized_query}%"

    return list(
        db.scalars(
            select(Stock)
            .where(
                or_(
                    Stock.ticker.ilike(search_pattern),
                    Stock.company_name.ilike(search_pattern),
                )
            )
            .order_by(Stock.ticker)
            .limit(limit)
        ).all()
    )


@router.get("/{ticker}", response_model=StockResponse)
def get_stock_by_ticker(ticker: str, db: Session = Depends(get_db)) -> Stock:
    stock = db.scalar(select(Stock).where(Stock.ticker == ticker.upper()))

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {ticker.upper()} not found",
        )

    return stock
