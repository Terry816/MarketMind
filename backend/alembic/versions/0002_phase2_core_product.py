"""phase2 core product

Revision ID: 0002_phase2_core_product
Revises: 0001_initial_schema
Create Date: 2026-05-09 00:00:00.000000
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0002_phase2_core_product"
down_revision: Union[str, None] = "0001_initial_schema"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("UPDATE users SET first_name = '' WHERE first_name IS NULL")
    op.execute("UPDATE users SET last_name = '' WHERE last_name IS NULL")
    op.alter_column("users", "first_name", existing_type=sa.String(length=100), nullable=False)
    op.alter_column("users", "last_name", existing_type=sa.String(length=100), nullable=False)

    op.add_column(
        "stocks",
        sa.Column(
            "current_price",
            sa.Numeric(precision=18, scale=4),
            server_default="0",
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_column("stocks", "current_price")
    op.alter_column("users", "last_name", existing_type=sa.String(length=100), nullable=True)
    op.alter_column("users", "first_name", existing_type=sa.String(length=100), nullable=True)
