
from datetime import date, time

from pydantic import BaseModel, ConfigDict, Field, model_validator


class TimeSlotCreate(BaseModel):
    slot_date: date
    start_time: time
    end_time: time
    duration_minutes: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.end_time <= self.start_time:
            raise ValueError("End time must be after start time")
        return self

class TimeSlotUpdate(BaseModel):

    start_time: time
    end_time: time

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.end_time <= self.start_time:
            raise ValueError("End time must be after start time")

        return self

class TimeSlotResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    doctor_id: int
    slot_date: date
    start_time: time
    end_time: time
