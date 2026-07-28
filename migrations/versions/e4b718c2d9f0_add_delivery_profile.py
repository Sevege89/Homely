"""add delivery profile fields

Revision ID: e4b718c2d9f0
Revises: d7e5b3c9a214
Create Date: 2026-07-28
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "e4b718c2d9f0"

down_revision: Union[
    str,
    Sequence[str],
    None,
] = "d7e5b3c9a214"

branch_labels: Union[
    str,
    Sequence[str],
    None,
] = None

depends_on: Union[
    str,
    Sequence[str],
    None,
] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column(
            "delivery_name",
            sa.String(length=150),
            nullable=True,
        ),
    )

    op.add_column(
        "users",
        sa.Column(
            "address",
            sa.String(length=500),
            nullable=True,
        ),
    )

    op.add_column(
        "users",
        sa.Column(
            "address_comment",
            sa.String(length=500),
            nullable=True,
        ),
    )


def downgrade() -> None:
    op.drop_column(
        "users",
        "address_comment",
    )

    op.drop_column(
        "users",
        "address",
    )

    op.drop_column(
        "users",
        "delivery_name",
    )