from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.cache import delete_cache, get_cache, set_cache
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
) -> list[dict[str, object]]:
    cache_key = f"watchlist:user:{current_user.id}"
    cached_watchlist = get_cache(cache_key)
    if cached_watchlist is not None:
        return cached_watchlist

    items = list(
        db.scalars(
            select(WatchlistItem)
            .options(joinedload(WatchlistItem.stock))
            .where(WatchlistItem.user_id == current_user.id)
            .order_by(WatchlistItem.created_at.desc())
        ).all()
    )
    payload = [
        WatchlistItemResponse.model_validate(item).model_dump(mode="json")
        for item in items
    ]
    set_cache(cache_key, payload, ttl_seconds=60 * 5)

    return payload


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
    delete_cache(f"watchlist:user:{current_user.id}")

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
    delete_cache(f"watchlist:user:{current_user.id}")

    return MessageResponse(message=f"{stock.ticker} removed from watchlist")
