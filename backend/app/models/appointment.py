
from __future__ import annotations

from sqlalchemy import Index, text
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Text,
    DateTime,
    ForeignKey,
    Identity,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.time_slot import TimeSlot
    from app.models.user import User


class Appointment(Base):

    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    slot_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("time_slots.id", ondelete="RESTRICT"),
        # unique=True,
        nullable=False
    )

    patient_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20), default="booked", nullable=False
    )

    reason: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp(),
        nullable=False
    )

    slot: Mapped[TimeSlot] = relationship(
        back_populates="appointments"
    )

    patient: Mapped[User] = relationship(
        back_populates="appointments"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('booked', 'cancelled', 'completed')",
            name="check_appointment_status"
        ),
        Index(
        "uq_appointments_booked_slot",
        "slot_id",
        unique=True,
        postgresql_where=text("status = 'booked'")
        ),
    )
