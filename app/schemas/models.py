from datetime import date

from pydantic import BaseModel, Field


class DriverIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    license_number: str = Field(min_length=3, max_length=40)
    license_expires: date
    phone: str = ""


class DriverOut(BaseModel):
    id: int
    full_name: str
    license_number: str
    license_expires: date
    phone: str
    status: str

    model_config = {"from_attributes": True}


class VehicleIn(BaseModel):
    plate: str = Field(min_length=3, max_length=20)
    model: str = ""
    capacity_kg: int = Field(gt=0)


class VehicleOut(BaseModel):
    id: int
    plate: str
    model: str
    capacity_kg: int
    status: str

    model_config = {"from_attributes": True}


class ClientIn(BaseModel):
    company: str = Field(min_length=2, max_length=160)
    contact_name: str = ""
    phone: str = ""
    email: str = ""


class ClientOut(BaseModel):
    id: int
    company: str
    contact_name: str
    phone: str
    email: str

    model_config = {"from_attributes": True}


class TripIn(BaseModel):
    origin: str = Field(min_length=2, max_length=160)
    destination: str = Field(min_length=2, max_length=160)
    cargo_weight: float = Field(gt=0)
    client_id: int


class AssignIn(BaseModel):
    driver_id: int
    vehicle_id: int


class TripOut(BaseModel):
    id: int
    origin: str
    destination: str
    cargo_weight: float
    status: str
    client_id: int
    driver_id: int | None
    vehicle_id: int | None

    model_config = {"from_attributes": True}
