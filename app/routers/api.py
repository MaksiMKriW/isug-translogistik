from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.models import Client, Driver, Vehicle
from app.repositories import TripRepository
from app.schemas.models import (
    AssignIn,
    ClientIn,
    ClientOut,
    DriverIn,
    DriverOut,
    TripIn,
    TripOut,
    VehicleIn,
    VehicleOut,
)
from app.services.trip_service import BusinessError, TripService

router = APIRouter()


def service(session: Session = Depends(get_session)) -> TripService:
    return TripService(session)


@router.get("/drivers", response_model=list[DriverOut])
def list_drivers(session: Session = Depends(get_session)):
    return list(session.query(Driver).order_by(Driver.id).all())


@router.post("/drivers", response_model=DriverOut, status_code=201)
def create_driver(data: DriverIn, session: Session = Depends(get_session)):
    driver = Driver(**data.model_dump())
    session.add(driver)
    session.commit()
    session.refresh(driver)
    return driver


@router.get("/vehicles", response_model=list[VehicleOut])
def list_vehicles(session: Session = Depends(get_session)):
    return list(session.query(Vehicle).order_by(Vehicle.id).all())


@router.post("/vehicles", response_model=VehicleOut, status_code=201)
def create_vehicle(data: VehicleIn, session: Session = Depends(get_session)):
    vehicle = Vehicle(**data.model_dump())
    session.add(vehicle)
    session.commit()
    session.refresh(vehicle)
    return vehicle


@router.get("/clients", response_model=list[ClientOut])
def list_clients(session: Session = Depends(get_session)):
    return list(session.query(Client).order_by(Client.id).all())


@router.post("/clients", response_model=ClientOut, status_code=201)
def create_client(data: ClientIn, session: Session = Depends(get_session)):
    client = Client(**data.model_dump())
    session.add(client)
    session.commit()
    session.refresh(client)
    return client


@router.get("/trips", response_model=list[TripOut])
def list_trips(session: Session = Depends(get_session)):
    return TripRepository(session).list_all()


@router.post("/trips", response_model=TripOut, status_code=201)
def create_trip(data: TripIn, svc: TripService = Depends(service)):
    try:
        return svc.create_trip(data.origin, data.destination, data.cargo_weight, data.client_id)
    except BusinessError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc


@router.post("/trips/{trip_id}/assign", response_model=TripOut)
def assign_trip(trip_id: int, data: AssignIn, svc: TripService = Depends(service)):
    try:
        return svc.assign(trip_id, data.driver_id, data.vehicle_id)
    except BusinessError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc


@router.post("/trips/{trip_id}/accept", response_model=TripOut)
def accept_trip(trip_id: int, svc: TripService = Depends(service)):
    try:
        return svc.accept(trip_id)
    except BusinessError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc


@router.post("/trips/{trip_id}/reject", response_model=TripOut)
def reject_trip(trip_id: int, svc: TripService = Depends(service)):
    try:
        return svc.reject(trip_id)
    except BusinessError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc


@router.post("/trips/{trip_id}/complete", response_model=TripOut)
def complete_trip(trip_id: int, svc: TripService = Depends(service)):
    try:
        return svc.complete(trip_id)
    except BusinessError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc
