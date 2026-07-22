"""migrate cart items to users

Revision ID: c2f4a7b91d10
Revises: 8aae470d702b
Create Date: 2026-07-23
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "c2f4a7b91d10"
down_revision: Union[str, Sequence[str], None] = "8aae470d702b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _column_names() -> set[str]:
    bind = op.get_bind()
    return {column["name"] for column in sa.inspect(bind).get_columns("cart_items")}


def upgrade() -> None:
    """Связывает позиции корзины с внутренним users.id."""

    columns = _column_names()

    if "telegram_id" not in columns:
        if "user_id" not in columns:
            raise RuntimeError("В cart_items отсутствуют user_id и telegram_id")

        # До этой миграции приложение хранило Telegram ID в колонке user_id.
        with op.batch_alter_table("cart_items", recreate="always") as batch_op:
            batch_op.alter_column(
                "user_id",
                new_column_name="telegram_id",
            )

    with op.batch_alter_table("cart_items", recreate="always") as batch_op:
        batch_op.add_column(
            sa.Column(
                "user_id",
                sa.Integer(),
                nullable=True,
            )
        )

    op.execute(
        sa.text(
            """
            UPDATE cart_items
            SET user_id = (
                SELECT users.id
                FROM users
                WHERE users.telegram_id = cart_items.telegram_id
            )
            """
        )
    )

    bind = op.get_bind()
    orphan_count = bind.execute(
        sa.text("SELECT COUNT(*) FROM cart_items WHERE user_id IS NULL")
    ).scalar_one()

    if orphan_count:
        raise RuntimeError(
            "Миграция остановлена: "
            f"{orphan_count} позиций корзины не связаны с users.telegram_id"
        )

    with op.batch_alter_table("cart_items", recreate="always") as batch_op:
        batch_op.drop_column("telegram_id")
        batch_op.alter_column(
            "user_id",
            existing_type=sa.Integer(),
            nullable=False,
        )
        batch_op.create_foreign_key(
            "fk_cart_items_user_id_users",
            "users",
            ["user_id"],
            ["id"],
        )

    op.create_index(
        "ix_cart_items_user_id",
        "cart_items",
        ["user_id"],
    )


def downgrade() -> None:
    """Возвращает хранение Telegram ID в позициях корзины."""

    with op.batch_alter_table("cart_items", recreate="always") as batch_op:
        batch_op.add_column(
            sa.Column(
                "telegram_id",
                sa.BigInteger(),
                nullable=True,
            )
        )

    op.execute(
        sa.text(
            """
            UPDATE cart_items
            SET telegram_id = (
                SELECT users.telegram_id
                FROM users
                WHERE users.id = cart_items.user_id
            )
            """
        )
    )

    bind = op.get_bind()
    orphan_count = bind.execute(
        sa.text("SELECT COUNT(*) FROM cart_items WHERE telegram_id IS NULL")
    ).scalar_one()

    if orphan_count:
        raise RuntimeError(
            "Откат остановлен: не удалось восстановить Telegram ID "
            f"для {orphan_count} позиций корзины"
        )

    op.drop_index("ix_cart_items_user_id", table_name="cart_items")

    with op.batch_alter_table("cart_items", recreate="always") as batch_op:
        batch_op.drop_column("user_id")
        batch_op.alter_column(
            "telegram_id",
            existing_type=sa.BigInteger(),
            nullable=False,
        )
