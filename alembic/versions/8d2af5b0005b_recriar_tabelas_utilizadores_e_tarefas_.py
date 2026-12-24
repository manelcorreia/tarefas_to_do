"""recriar tabelas utilizadores e tarefas com cargo

Revision ID: 8d2af5b0005b
Revises: 2007cf41fcca
Create Date: 2026-12-24 12:46:55.099975

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8d2af5b0005b'
down_revision: Union[str, Sequence[str], None] = '2007cf41fcca'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "utilizadores",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("nome", sa.String(length=120), nullable=False),
        sa.Column("nome_utilizador", sa.String(length=120), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("password_hash", sa.String(length=250), nullable=False),
        sa.Column(
            "cargo",
            sa.String(length=120),
            server_default=sa.text("'user'"),
            nullable=False,
        ),
        sa.UniqueConstraint("email"),
        sa.UniqueConstraint("nome_utilizador"),
    )
    op.create_table(
        "tarefas",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("nome", sa.String(length=120), nullable=False),
        sa.Column("prioridade", sa.Integer(), nullable=False),
        sa.Column("concluida", sa.Boolean(), nullable=False),
        sa.Column(
            "data_registo",
            sa.Date(),
            server_default=sa.text("CURRENT_DATE"),
            nullable=False,
        ),
        sa.Column(
            "utilizador_id",
            sa.Integer(),
            sa.ForeignKey("utilizadores.id", ondelete="CASCADE"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_table("tarefas")
    op.drop_table("utilizadores")
