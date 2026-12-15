
from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Text,
    Integer,
    DateTime,
    Identity,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.doctor import Doctor
    from app.models.appointment import Appointment


class User(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20), nullable=False
    )

    failed_attempts: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )

    locked_until: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    doctor: Mapped[Doctor | None] = relationship(
        back_populates="user", uselist=False
    )

    appointments: Mapped[list[Appointment]] = relationship(
        back_populates="patient"
    )

    

    __table_args__ = (
        CheckConstraint(
            "role IN ('patient', 'doctor', 'admin')",
            name="check_user_role"
        ),
        CheckConstraint(
            "failed_attempts >= 0",
            name="check_failed_attempts"
        ),
    )
