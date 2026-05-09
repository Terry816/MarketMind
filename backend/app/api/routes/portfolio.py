from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.core.cache import delete_cache, get_cache, set_cache
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.portfolio import PortfolioHolding
from app.models.stock import Stock
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.portfolio import (
    PortfolioAnalyticsResponse,
    PortfolioHoldingCreate,
    PortfolioHoldingResponse,
    PortfolioHoldingUpdate,
)
from app.services.portfolio_service import calculate_holding_metrics, calculate_portfolio_analytics

router = APIRouter()


def _portfolio_cache_key(user_id: int) -> str:
    return f"portfolio:analytics:user:{user_id}"


def _get_user_holding(db: Session, holding_id: int, user_id: int) -> PortfolioHolding:
    holding = db.scalar(
        select(PortfolioHolding)
        .options(joinedload(PortfolioHolding.stock))
        .where(
            PortfolioHolding.id == holding_id,
            PortfolioHolding.user_id == user_id,
        )
    )

    if holding is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio holding not found",
        )

    return holding


@router.get("/holdings", response_model=list[PortfolioHoldingResponse])
def get_portfolio_holdings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict[str, object]]:
    holdings = list(
        db.scalars(
            select(PortfolioHolding)
            .options(joinedload(PortfolioHolding.stock))
            .where(PortfolioHolding.user_id == current_user.id)
            .order_by(PortfolioHolding.created_at.desc())
        ).all()
    )

    return [calculate_holding_metrics(holding) for holding in holdings]


@router.post("/holdings", response_model=PortfolioHoldingResponse, status_code=status.HTTP_201_CREATED)
def add_portfolio_holding(
    payload: PortfolioHoldingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, object]:
    ticker = payload.ticker.upper()
    stock = db.scalar(select(Stock).where(Stock.ticker == ticker))

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {ticker} not found",
        )

    existing_holding = db.scalar(
        select(PortfolioHolding).where(
            PortfolioHolding.user_id == current_user.id,
            PortfolioHolding.stock_id == stock.id,
        )
    )

    if existing_holding is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Holding already exists. Edit existing holding instead.",
        )

    holding = PortfolioHolding(
        user_id=current_user.id,
        stock_id=stock.id,
        shares=payload.shares,
        average_cost=payload.average_cost,
    )

    db.add(holding)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Holding already exists. Edit existing holding instead.",
        ) from exc

    db.refresh(holding)
    holding.stock = stock
    delete_cache(_portfolio_cache_key(current_user.id))

    return calculate_holding_metrics(holding)


@router.put("/holdings/{holding_id}", response_model=PortfolioHoldingResponse)
def update_portfolio_holding(
    holding_id: int,
    payload: PortfolioHoldingUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, object]:
    holding = _get_user_holding(db, holding_id, current_user.id)
    holding.shares = payload.shares
    holding.average_cost = payload.average_cost

    db.add(holding)
    db.commit()
    db.refresh(holding)
    delete_cache(_portfolio_cache_key(current_user.id))

    return calculate_holding_metrics(holding)


@router.delete("/holdings/{holding_id}", response_model=MessageResponse)
def delete_portfolio_holding(
    holding_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    holding = _get_user_holding(db, holding_id, current_user.id)
    ticker = holding.stock.ticker

    db.delete(holding)
    db.commit()
    delete_cache(_portfolio_cache_key(current_user.id))

    return MessageResponse(message=f"{ticker} removed from portfolio")


@router.get("/analytics", response_model=PortfolioAnalyticsResponse)
def get_portfolio_analytics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, object]:
    cache_key = _portfolio_cache_key(current_user.id)
    cached_analytics = get_cache(cache_key)
    if cached_analytics is not None:
        return cached_analytics

    holdings = list(
        db.scalars(
            select(PortfolioHolding)
            .options(joinedload(PortfolioHolding.stock))
            .where(PortfolioHolding.user_id == current_user.id)
        ).all()
    )

    analytics = calculate_portfolio_analytics(holdings)
    payload = PortfolioAnalyticsResponse.model_validate(analytics).model_dump(mode="json")
    set_cache(cache_key, payload, ttl_seconds=60 * 5)

    return payload
