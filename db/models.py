from datetime import datetime
from typing import Optional, Union

from sqlalchemy import String, Integer, Boolean, Float, DateTime, BigInteger
from sqlalchemy.orm import DeclarativeBase,Mapped, mapped_column


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    sub_days: Mapped[int] = mapped_column(Integer, default=0)

class UserSettings(Base):
    __tablename__ = "user_settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    item: Mapped[list] = mapped_column(String)
    storage: Mapped[int] = mapped_column(Integer)
    city: Mapped[str] = mapped_column(String)
    state: Mapped[str] = mapped_column(String)
    color: Mapped[str] = mapped_column(String)
    price_range: Mapped[str] = mapped_column(String)
    percent_market: Mapped[int] = mapped_column(Integer)

    

