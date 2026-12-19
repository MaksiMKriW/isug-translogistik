from datetime import date

from sqlalchemy.orm import Session

from app.models import Client, Driver, Trip, Vehicle
from app.repositories import TripRepository


class BusinessError(Exception):
    def __init__(self, message: str):
        self.message = message


class TripService:
    """Бизнес-логика рейса. Правила из лабораторной работы №3."""

    def __init__(self, session: Session):
        self.session = session
        self.trips = TripRepository(session)

    def create_trip(self, origin: str, destination: str, cargo_weight: float, client_id: int) -> Trip:
        client = self.session.get(Client, client_id)
        if client is None:
            raise BusinessError("Клиент не найден")
        trip = Trip(
            origin=origin,
            destination=destination,
            cargo_weight=cargo_weight,
            client_id=client_id,
            status="waiting",
        )
        return self.trips.add(trip)

    def assign(self, trip_id: int, driver_id: int, vehicle_id: int) -> Trip:
        trip = self.trips.get(trip_id)
        if trip is None:
            raise BusinessError("Рейс не найден")
        if trip.status not in ("waiting", "rejected"):
            raise BusinessError("Назначить можно только рейс в ожидании")

        driver = self.session.get(Driver, driver_id)
        vehicle = self.session.get(Vehicle, vehicle_id)
        if driver is None or vehicle is None:
            raise BusinessError("Водитель или машина не найдены")

        if driver.license_expires < date.today():
            raise BusinessError("Срок прав водителя истёк")
        if driver.status != "free":
            raise BusinessError("Водитель уже занят")
        if vehicle.status != "free":
            raise BusinessError("Машина уже занята")
        if trip.cargo_weight > vehicle.capacity_kg:
            raise BusinessError("Вес груза больше грузоподъёмности машины")

        trip.driver_id = driver.id
        trip.vehicle_id = vehicle.id
        trip.status = "assigned"
        self.session.commit()
        self.session.refresh(trip)
        return trip

    def accept(self, trip_id: int) -> Trip:
        trip = self.trips.get(trip_id)
        if trip is None or trip.driver is None or trip.vehicle is None:
            raise BusinessError("Рейс не назначен")
        if trip.status != "assigned":
            raise BusinessError("Принять можно только назначенный рейс")
        trip.driver.status = "busy"
        trip.vehicle.status = "busy"
        trip.status = "in_progress"
        self.session.commit()
        self.session.refresh(trip)
        return trip

    def reject(self, trip_id: int) -> Trip:
        trip = self.trips.get(trip_id)
        if trip is None:
            raise BusinessError("Рейс не найден")
        if trip.status not in ("assigned", "in_progress"):
            raise BusinessError("Отклонить этот рейс нельзя")
        if trip.driver:
            trip.driver.status = "free"
        if trip.vehicle:
            trip.vehicle.status = "free"
        trip.status = "rejected"
        self.session.commit()
        self.session.refresh(trip)
        return trip

    def complete(self, trip_id: int) -> Trip:
        trip = self.trips.get(trip_id)
        if trip is None or trip.status != "in_progress":
            raise BusinessError("Завершить можно только рейс в работе")
        if trip.driver:
            trip.driver.status = "free"
        if trip.vehicle:
            trip.vehicle.status = "free"
        trip.status = "completed"
        self.session.commit()
        self.session.refresh(trip)
        return trip
