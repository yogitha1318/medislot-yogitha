
from __future__ import annotations

from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    String,
    Numeric,
    ForeignKey,
    Identity,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.time_slot import TimeSlot


class Doctor(Base):

    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="RESTRICT"),
        unique=True,
        nullable=False
    )

    specialization: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    consultation_fee: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    user: Mapped[User] = relationship(
        back_populates="doctor"
    )

    time_slots: Mapped[list[TimeSlot]] = relationship(
        back_populates="doctor"
    )

    __table_args__ = (
        CheckConstraint(
            "consultation_fee > 0",
            name="check_consultation_fee"
        ),
    )
