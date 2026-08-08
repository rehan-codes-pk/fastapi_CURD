"""create table users

Revision ID: 75265b5e9934
Revises: 7e2ab5625b1c
Create Date: 2026-08-07 02:36:58.316241

"""
from datetime import timezone
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '75265b5e9934'
down_revision: Union[str, Sequence[str], None] = '7e2ab5625b1c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
                    sa.Column("id",sa.Integer(),nullable=False,primary_key=True),
                    sa.Column("email",sa.String(),nullable=False,unique=True),
                    sa.Column("password",sa.String(),nullable=False),
                    sa.Column("created_at",sa.TIMESTAMP(timezone=True),server_default=sa.text("now()"),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass
