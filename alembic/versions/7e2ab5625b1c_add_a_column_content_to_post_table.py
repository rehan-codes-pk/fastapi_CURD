"""add a column content  to post table

Revision ID: 7e2ab5625b1c
Revises: 8018a3bc5259
Create Date: 2026-08-07 01:43:56.167968

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7e2ab5625b1c'
down_revision: Union[str, Sequence[str], None] = '8018a3bc5259'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column("content",sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
    pass
