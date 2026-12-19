from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Trip(Base):
    __tablename__ = "trips"

    id: Mapped[int] = mapped_column(primary_key=True)
    origin: Mapped[str] = mapped_column(String(160))
    destination: Mapped[str] = mapped_column(String(160))
    cargo_weight: Mapped[float] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String(30), default="waiting")
    # waiting / assigned / in_progress / completed / rejected

    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    driver_id: Mapped[int | None] = mapped_column(ForeignKey("drivers.id"), nullable=True)
    vehicle_id: Mapped[int | None] = mapped_column(ForeignKey("vehicles.id"), nullable=True)

    client: Mapped["Client"] = relationship(back_populates="trips")
    driver: Mapped["Driver | None"] = relationship(back_populates="trips")
    vehicle: Mapped["Vehicle | None"] = relationship(back_populates="trips")
