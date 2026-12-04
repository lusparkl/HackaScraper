from datetime import datetime
from sqlalchemy import ForeignKey, JSON, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base


class Channel(Base):
    __tablename__ = "channels"

    id: Mapped[int] = mapped_column(primary_key=True)
    handle: Mapped[str] = mapped_column(String(64), unique=True)
    last_seen_sent_time: Mapped[datetime] = mapped_column(default=0)


class Hackathon(Base):
    __tablename__= "hackathons"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    description: Mapped[str]
    location: Mapped[list[str] | None]
    start_date: Mapped[datetime | None]
    regestration_link: Mapped[str | None]
    source_links: Mapped[list[str]]
