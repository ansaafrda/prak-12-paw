import os
import sys
from logging.config import fileConfig

from dotenv import load_dotenv
from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# Jalankan dari folder uts-api/: agar "database" dan "models" bisa diimpor.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".env"))

config = context.config
# URL basis data diambil dari .env (password tidak pernah ditulis di repo).
config.set_main_option("sqlalchemy.url", os.environ["DATABASE_URL"])

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

from database import Base
from models import Item, Kategori  # noqa: F401  (agar tabel terdaftar di metadata)
target_metadata = Base.metadata

# Tabel versi sendiri, supaya tidak bentrok dengan alembic API KRS (app/).
VERSION_TABLE = "alembic_version_resep"


def include_object(object, name, type_, reflected, compare_to):
    """Alembic di sini hanya mengurus tabel kategori dan item."""
    if type_ == "table":
        return name in ("kategori", "item")
    return True


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_object=include_object,
        version_table=VERSION_TABLE,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_object=include_object,
            version_table=VERSION_TABLE,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
