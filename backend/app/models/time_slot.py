
from __future__ import annotations

from datetime import date, time

from sqlalchemy import (
    BigInteger,
    Date,
    Time,
    ForeignKey,
    Identity,
    UniqueConstraint,
    CheckConstraint,
    Index,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.doctor import Doctor
    from app.models.appointment import Appointment


class TimeSlot(Base):

    __tablename__ = "time_slots"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    doctor_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("doctors.id", ondelete="RESTRICT"),
        nullable=False
    )

    slot_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    start_time: Mapped[time] = mapped_column(
        Time, nullable=False
    )

    end_time: Mapped[time] = mapped_column(
        Time, nullable=False
    )

    doctor: Mapped[Doctor] = relationship(
        back_populates="time_slots"
    )

    appointment: Mapped[Appointment | None] = relationship(
        back_populates="slot", uselist=False
    )

    __table_args__ = (
        UniqueConstraint(
            "doctor_id",
            "slot_date",
            "start_time",
            name="uq_doctor_slot"
        ),
        CheckConstraint(
            "end_time > start_time",
            name="check_slot_time"
        ),
        Index(
            "idx_time_slots_doctor_date",
            "doctor_id",
            "slot_date"
        ),
    )
