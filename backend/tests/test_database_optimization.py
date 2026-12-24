
from datetime import date, time
from unittest.mock import MagicMock

import pytest
from sqlalchemy.exc import IntegrityError

from app.services import appointment_service, slot_service


def test_booking_rolls_back_when_database_rejects_duplicate():
    db = MagicMock()

    slot = MagicMock()
    slot.id = 1
    slot.doctor_id = 101
    slot.slot_date = date(2026, 12, 24)

    # First query returns the slot.
    # Second query finds no existing booking.
    db.scalar.side_effect = [slot, None]

    appointment_data = MagicMock()
    appointment_data.slot_id = 1
    appointment_data.reason = "General checkup"

    # Simulate the database rejecting a duplicate booking.
    db.commit.side_effect = IntegrityError(
        "INSERT",
        {},
        Exception("Duplicate booking")
    )

    with pytest.raises(
        ValueError,
        match="Time slot is already booked"
    ):
        appointment_service.book_appointment(
            db,
            201,
            appointment_data
        )

    db.add.assert_called_once()
    db.rollback.assert_called_once()


def test_bulk_slot_creation_uses_one_add_all_and_one_commit():
    db = MagicMock()
    db.scalar.return_value = MagicMock()  # Doctor exists.

    slot_data = MagicMock()
    slot_data.slot_date = date(2026, 12, 24)
    slot_data.start_time = time(9, 0)
    slot_data.end_time = time(10, 0)
    slot_data.duration_minutes = 30

    result = slot_service.create_slots(
        db,
        101,
        slot_data
    )

    # Two 30-minute slots should be created.
    assert len(result) == 2

    # All slots should be added together.
    db.add_all.assert_called_once()

    added_slots = db.add_all.call_args[0][0]
    assert len(added_slots) == 2

    # Only one database commit is needed.
    db.commit.assert_called_once()

    # Each slot is refreshed after saving.
    assert db.refresh.call_count == 2


def test_bulk_slot_creation_rolls_back_on_integrity_error():
    db = MagicMock()
    db.scalar.return_value = MagicMock()  # Doctor exists.

    slot_data = MagicMock()
    slot_data.slot_date = date(2026, 12, 24)
    slot_data.start_time = time(9, 0)
    slot_data.end_time = time(10, 0)
    slot_data.duration_minutes = 30

    db.commit.side_effect = IntegrityError(
        "INSERT",
        {},
        Exception("Duplicate slot")
    )

    with pytest.raises(
        ValueError,
        match="One or more time slots already exist"
    ):
        slot_service.create_slots(
            db,
            101,
            slot_data
        )

    db.add_all.assert_called_once()
    db.commit.assert_called_once()
    db.rollback.assert_called_once()


