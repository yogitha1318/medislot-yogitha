
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.time_slot import TimeSlotResponse


class AppointmentCreate(BaseModel):
    slot_id: int = Field(gt=0)
    reason: str | None = None


class AppointmentReschedule(BaseModel):
    slot_id: int = Field(gt=0)


class AppointmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slot_id: int
    patient_id: int
    status: str
    reason: str | None
    created_at: datetime
    slot: TimeSlotResponse
