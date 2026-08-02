"""create users table

Revision ID: 8aae470d702b
Revises: 4f1a2b3c4d5e
Create Date: 2026-07-22 22:50:34.242437
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "8aae470d702b"
down_revision: Union[str, Sequence[str], None] = "4f1a2b3c4d5e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Создание таблицы пользователей и добавление slug ресторану."""

    op.create_table(
        "users",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "telegram_id",
            sa.BigInteger(),
            nullable=False,
        ),
        sa.Column(
            "username",
            sa.String(length=100),
            nullable=True,
        ),
        sa.Column(
            "first_name",
            sa.String(length=100),
            nullable=False,
        ),
        sa.Column(
            "last_name",
            sa.String(length=100),
            nullable=True,
        ),
        sa.Column(
            "phone",
            sa.String(length=30),
            nullable=True,
        ),
        sa.Column(
            "language_code",
            sa.String(length=10),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("(CURRENT_TIMESTAMP)"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("(CURRENT_TIMESTAMP)"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_users_telegram_id",
        "users",
        ["telegram_id"],
        unique=True,
    )

    op.add_column(
        "restaurants",
        sa.Column(
            "slug",
            sa.String(length=100),
            nullable=False,
        ),
    )

    op.create_index(
        "ux_restaurants_slug",
        "restaurants",
        ["slug"],
        unique=True,
    )


def downgrade() -> None:
    """Удаление добавленных изменений."""

    op.drop_index(
        "ux_restaurants_slug",
        table_name="restaurants",
    )

    op.drop_column(
        "restaurants",
        "slug",
    )

    op.drop_index(
        "ix_users_telegram_id",
        table_name="users",
    )

    op.drop_table("users")
