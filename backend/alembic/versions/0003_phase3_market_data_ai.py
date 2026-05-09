"""phase3 market data and ai

Revision ID: 0003_phase3_market_data_ai
Revises: 0002_phase2_core_product
Create Date: 2026-05-09 00:00:00.000000
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0003_phase3_market_data_ai"
down_revision: Union[str, None] = "0002_phase2_core_product"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("stocks", sa.Column("currency", sa.String(length=10), nullable=True))
    op.add_column("stocks", sa.Column("country", sa.String(length=100), nullable=True))
    op.add_column("stocks", sa.Column("website", sa.String(length=255), nullable=True))
    op.add_column("stocks", sa.Column("market_cap", sa.BigInteger(), nullable=True))
    op.add_column("stocks", sa.Column("previous_close", sa.Numeric(precision=18, scale=4), nullable=True))
    op.add_column("stocks", sa.Column("fifty_two_week_high", sa.Numeric(precision=18, scale=4), nullable=True))
    op.add_column("stocks", sa.Column("fifty_two_week_low", sa.Numeric(precision=18, scale=4), nullable=True))
    op.add_column("stocks", sa.Column("data_provider", sa.String(length=50), nullable=True))
    op.add_column("stocks", sa.Column("last_profile_sync_at", sa.DateTime(timezone=True), nullable=True))
    op.add_column("stocks", sa.Column("last_price_sync_at", sa.DateTime(timezone=True), nullable=True))

    op.add_column("ai_summaries", sa.Column("model", sa.String(length=100), nullable=True))
    op.add_column("ai_summaries", sa.Column("input_snapshot", sa.JSON(), nullable=True))


def downgrade() -> None:
    op.drop_column("ai_summaries", "input_snapshot")
    op.drop_column("ai_summaries", "model")

    op.drop_column("stocks", "last_price_sync_at")
    op.drop_column("stocks", "last_profile_sync_at")
    op.drop_column("stocks", "data_provider")
    op.drop_column("stocks", "fifty_two_week_low")
    op.drop_column("stocks", "fifty_two_week_high")
    op.drop_column("stocks", "previous_close")
    op.drop_column("stocks", "market_cap")
    op.drop_column("stocks", "website")
    op.drop_column("stocks", "country")
    op.drop_column("stocks", "currency")
