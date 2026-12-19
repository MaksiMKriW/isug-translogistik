"""Проверка репозитория из ЛР 4. Запуск: python -m examples.test_repository"""

from datetime import date, timedelta

from app.db.base import Base
from app.db.engine import engine
from app.db.session import SessionLocal
from app.models import Client, Driver, Trip, Vehicle
from app.repositories import TripRepository


def main():
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        client = Client(company="ООО Ромашка", contact_name="Иванов", phone="+79000000001")
        driver = Driver(
            full_name="Петров Пётр",
            license_number="77AB123456",
            license_expires=date.today() + timedelta(days=400),
            phone="+79000000002",
        )
        vehicle = Vehicle(plate="А123ВС33", model="ГАЗель", capacity_kg=1500)
        session.add_all([client, driver, vehicle])
        session.commit()

        repo = TripRepository(session)
        trip = repo.add(
            Trip(
                origin="Владимир",
                destination="Москва",
                cargo_weight=800,
                client_id=client.id,
            )
        )
        print("Создан рейс:", trip.id, trip.origin, "->", trip.destination)
        print("Свободные водители:", [d.full_name for d in repo.free_drivers()])
        print("Подходящие машины:", [v.plate for v in repo.free_vehicles(800)])
        print("Все рейсы:", [(t.id, t.status) for t in repo.list_all()])
    finally:
        session.close()


if __name__ == "__main__":
    main()
