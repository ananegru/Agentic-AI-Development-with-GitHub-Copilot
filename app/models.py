from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class ParcelStatus(StrEnum):
    REGISTERED = "registered"
    IN_TRANSIT = "in_transit"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"
    EXCEPTION = "exception"


class TrackingEvent(BaseModel):
    occurred_at: datetime
    status: ParcelStatus
    location: str
    description: str


class ParcelCreate(BaseModel):
    recipient_name: str = Field(min_length=1, max_length=100)
    destination_city: str = Field(min_length=1, max_length=100)
    postcode: str = Field(pattern=r"^\d{4} ?[A-Z]{2}$", examples=["1012 AB"])
    service: Literal["standard", "express"] = "standard"
    weight_kg: float = Field(gt=0, le=30)


class EventCreate(BaseModel):
    status: ParcelStatus
    location: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=200)


class DeliveryWindow(BaseModel):
    start: datetime
    end: datetime


class Parcel(BaseModel):
    tracking_id: str
    recipient_name: str
    destination_city: str
    postcode: str
    service: Literal["standard", "express"]
    weight_kg: float
    status: ParcelStatus
    created_at: datetime
    events: list[TrackingEvent] = []
    estimated_delivery: DeliveryWindow | None = None
