from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(primary_key=True)
    plate: Mapped[str] = mapped_column(String(20), unique=True)
    model: Mapped[str] = mapped_column(String(80), default="")
    capacity_kg: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(20), default="free")  # free / busy

    trips: Mapped[list["Trip"]] = relationship(back_populates="vehicle")
