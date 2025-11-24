import os
from typing import Iterable, Mapping

from sqlalchemy import Table, create_engine, insert, MetaData
from sqlalchemy.engine import Engine

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


def get_engine() -> Engine:
    db_url = os.environ.get("DATABASE_URL") or "postgresql://tennis_user:tennis_user_123@localhost:5432/tennis"
    return create_engine(db_url, future=True)


def insert_rows(engine: Engine, table_name: str, rows: Iterable[Mapping]):
    metadata = MetaData()
    metadata.reflect(bind=engine, only=[table_name])
    table = Table(table_name, metadata, autoload_with=engine)
    stmt = insert(table)
    with engine.begin() as conn:
        conn.execute(stmt, list(rows))
