"""add some othere colums to post table

Revision ID: 990c2dc37e69
Revises: 06f7799a5acc
Create Date: 2026-08-07 04:29:23.738246

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '990c2dc37e69'
down_revision: Union[str, Sequence[str], None] = '06f7799a5acc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("posts",sa.Column("published",sa.Boolean(),nullable=False,server_default="True"))
    op.add_column("posts",sa.Column("created_at",sa.TIMESTAMP(timezone=True),server_default=sa.text("now()"),nullable=False))

    """Upgrade schema."""
    pass


def downgrade() -> None:
    op.drop_column(table_name="posts",column_name="published")
    op.drop_column(table_name="posts",column_name="created_at")
    """Downgrade schema."""
    pass
