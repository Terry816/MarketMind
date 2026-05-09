from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.security import get_current_user
from app.db.session import get_db
from app.models.stock import Stock
from app.models.user import User
from app.models.watchlist import WatchlistItem
from app.schemas.common import MessageResponse
from app.schemas.watchlist import WatchlistItemResponse

router = APIRouter()


@router.get("", response_model=list[WatchlistItemResponse])
def get_watchlist(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[WatchlistItem]:
    return list(
        db.scalars(
            select(WatchlistItem)
            .options(joinedload(WatchlistItem.stock))
            .where(WatchlistItem.user_id == current_user.id)
            .order_by(WatchlistItem.created_at.desc())
        ).all()
    )


@router.post("/{ticker}", response_model=WatchlistItemResponse, status_code=status.HTTP_201_CREATED)
def add_watchlist_item(
    ticker: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> WatchlistItem:
    stock = db.scalar(select(Stock).where(Stock.ticker == ticker.upper()))

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {ticker.upper()} not found",
        )

    existing_item = db.scalar(
        select(WatchlistItem)
        .options(joinedload(WatchlistItem.stock))
        .where(
            WatchlistItem.user_id == current_user.id,
            WatchlistItem.stock_id == stock.id,
        )
    )

    if existing_item is not None:
        return existing_item

    item = WatchlistItem(user_id=current_user.id, stock_id=stock.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    item.stock = stock

    return item


@router.delete("/{ticker}", response_model=MessageResponse)
def delete_watchlist_item(
    ticker: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    stock = db.scalar(select(Stock).where(Stock.ticker == ticker.upper()))

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {ticker.upper()} not found",
        )

    item = db.scalar(
        select(WatchlistItem).where(
            WatchlistItem.user_id == current_user.id,
            WatchlistItem.stock_id == stock.id,
        )
    )

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{stock.ticker} is not in your watchlist",
        )

    db.delete(item)
    db.commit()

    return MessageResponse(message=f"{stock.ticker} removed from watchlist")
