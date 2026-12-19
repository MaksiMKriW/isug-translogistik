from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Driver, Trip, Vehicle


class TripRepository:
    """Паттерн Repository: вся работа с рейсами идёт через этот класс."""

    def __init__(self, session: Session):
        self.session = session

    def add(self, trip: Trip) -> Trip:
        self.session.add(trip)
        self.session.commit()
        self.session.refresh(trip)
        return trip

    def get(self, trip_id: int) -> Trip | None:
        return self.session.get(Trip, trip_id)

    def list_all(self) -> list[Trip]:
        return list(self.session.scalars(select(Trip).order_by(Trip.id)))

    def list_by_status(self, status: str) -> list[Trip]:
        stmt = select(Trip).where(Trip.status == status).order_by(Trip.id)
        return list(self.session.scalars(stmt))

    def free_drivers(self) -> list[Driver]:
        today = date.today()
        stmt = select(Driver).where(
            Driver.status == "free",
            Driver.license_expires >= today,
        )
        return list(self.session.scalars(stmt))

    def free_vehicles(self, min_capacity: float) -> list[Vehicle]:
        stmt = select(Vehicle).where(
            Vehicle.status == "free",
            Vehicle.capacity_kg >= min_capacity,
        )
        return list(self.session.scalars(stmt))

    def update_status(self, trip: Trip, status: str) -> Trip:
        trip.status = status
        self.session.commit()
        self.session.refresh(trip)
        return trip

    def delete(self, trip: Trip) -> None:
        self.session.delete(trip)
        self.session.commit()
