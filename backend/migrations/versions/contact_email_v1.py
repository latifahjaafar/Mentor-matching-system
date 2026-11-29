"""Add a separate participant contact email."""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "contact_email_v1"
down_revision: Union[str, Sequence[str], None] = "mentor_contacts_work_opt_out"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    columns = {column["name"] for column in sa.inspect(op.get_bind()).get_columns("users")}
    if "contact_email" not in columns:
        op.add_column(
            "users",
            sa.Column("contact_email", sa.String(length=255), nullable=False, server_default=""),
        )


def downgrade() -> None:
    columns = {column["name"] for column in sa.inspect(op.get_bind()).get_columns("users")}
    if "contact_email" in columns:
        op.drop_column("users", "contact_email")
