
from datetime import date
from unittest.mock import MagicMock, patch

from app.services import appointment_service


def test_booking_clears_slot_cache():

    db = MagicMock()

    slot = MagicMock()
    slot.id = 1
    slot.doctor_id = 101
    slot.slot_date = date(2026, 12, 23)

    appointment = MagicMock()
    appointment.id = 501

    # First query returns slot.
    # Second query finds no existing appointment.
    # Third query returns the created appointment.
    db.scalar.side_effect = [
        slot,
        None,
        appointment
    ]

    appointment_data = MagicMock()
    appointment_data.slot_id = 1
    appointment_data.reason = "General checkup"

    with patch(
        "app.services.appointment_service.clear_doctor_slot_cache"
    ) as mock_clear:

        result = appointment_service.book_appointment(
            db,
            201,
            appointment_data
        )

        assert result == appointment

        mock_clear.assert_called_once_with(
            101,
            date(2026, 12, 23)
        )


def test_cancellation_clears_slot_cache():

    db = MagicMock()

    appointment = MagicMock()
    appointment.id = 501
    appointment.slot_id = 1
    appointment.patient_id = 201
    appointment.status = "booked"

    slot = MagicMock()
    slot.doctor_id = 101
    slot.slot_date = date(2026, 12, 23)

    db.scalar.side_effect = [
        appointment,
        slot
    ]

    with patch(
        "app.services.appointment_service.clear_doctor_slot_cache"
    ) as mock_clear:

        result = appointment_service.cancel_appointment(
            db,
            501,
            201
        )

        assert result == appointment
        assert appointment.status == "cancelled"

        mock_clear.assert_called_once_with(
            101,
            date(2026, 12, 23)
        )


def test_rescheduling_clears_old_and_new_slot_caches():

    db = MagicMock()

    appointment = MagicMock()
    appointment.id = 501
    appointment.slot_id = 1
    appointment.patient_id = 201
    appointment.status = "booked"

    old_slot = MagicMock()
    old_slot.doctor_id = 101
    old_slot.slot_date = date(2026, 12, 23)

    new_slot = MagicMock()
    new_slot.id = 2
    new_slot.doctor_id = 102
    new_slot.slot_date = date(2026, 12, 24)

    updated_appointment = MagicMock()
    updated_appointment.id = 501

    # Appointment, old slot, new slot,
    # no existing appointment, updated appointment.
    db.scalar.side_effect = [
        appointment,
        old_slot,
        new_slot,
        None,
        updated_appointment
    ]

    with patch(
        "app.services.appointment_service.clear_doctor_slot_cache"
    ) as mock_clear:

        result = appointment_service.reschedule_appointment(
            db,
            501,
            201,
            2
        )

        assert result == updated_appointment

        assert mock_clear.call_count == 2

        mock_clear.assert_any_call(
            101,
            date(2026, 12, 23)
        )

        mock_clear.assert_any_call(
            102,
            date(2026, 12, 24)
        )

