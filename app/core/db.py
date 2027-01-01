from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url.get_secret_value(), pool_pre_ping=True)

SessionLocal = sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    """Every table model inherits from this"""


def get_session() -> Iterator[Session]:
    """one database session per request, always closed afterwards"""
    with SessionLocal() as session:
        yield session


# Use in endpoints as `session: SessionDep`. Annotated keeps Depends out of the default value.
SessionDep = Annotated[Session, Depends(get_session)]
