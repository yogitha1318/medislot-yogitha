"""Tests for clinic.py - DO NOT change this file. Fix clinic.py until all tests pass."""
from datetime import date

import pytest

from clinic import (Clinic, SlotAlreadyBookedError, age_on, generate_slots, is_overlapping,
                    is_valid_mobile, next_working_day)

DAY = date(2026, 12, 9)
NEXT_DAY = date(2026, 12, 10)


def test_generate_slots_end_on_time():
    assert generate_slots("09:00", "10:00", 15) == ["09:00", "09:15", "09:30", "09:45"]


def test_touching_slots_do_not_overlap():
    assert not is_overlapping("10:00", "10:30", "10:30", "11:00")


def test_real_overlap_is_detected():
    assert is_overlapping("10:00", "10:30", "10:15", "10:45")


def test_age_after_birthday():
    assert age_on(date(2000, 6, 15), date(2026, 12, 9)) == 26


def test_age_before_birthday():
    assert age_on(date(2000, 6, 15), date(2026, 3, 1)) == 25


def test_mobile_validation():
    assert is_valid_mobile("9876543210")
    assert not is_valid_mobile("98765abcde")
    assert not is_valid_mobile("1234567890")


def test_saturday_next_working_day_is_monday():
    assert next_working_day(date(2026, 12, 12)) == date(2026, 12, 14)


def test_weekday_next_working_day_is_tomorrow():
    assert next_working_day(date(2026, 12, 9)) == date(2026, 12, 10)


def test_doctors_grouped_by_specialization():
    c = Clinic()
    c.add_doctor(1, "Dr. Meena", "Dental")
    c.add_doctor(2, "Dr. Arjun", "Dental")
    c.add_doctor(3, "Dr. Kavya", "ENT")
    assert c.doctors_by_specialization() == {"Dental": ["Dr. Meena", "Dr. Arjun"], "ENT": ["Dr. Kavya"]}


def test_double_booking_is_blocked():
    c = Clinic()
    c.book(1, DAY, "09:00", "Ravi")
    with pytest.raises(SlotAlreadyBookedError):
        c.book(1, DAY, "09:00", "Sita")


def test_cannot_cancel_someone_elses_appointment():
    c = Clinic()
    c.book(1, DAY, "09:00", "Ravi")
    with pytest.raises(PermissionError):
        c.cancel(1, DAY, "09:00", "Sita")
    assert c.appointments[(1, DAY, "09:00")] == "Ravi"


def test_failed_reschedule_keeps_old_appointment():
    c = Clinic()
    c.book(1, DAY, "09:00", "Ravi")
    c.book(1, DAY, "09:15", "Sita")
    with pytest.raises(SlotAlreadyBookedError):
        c.reschedule(1, DAY, "09:00", DAY, "09:15", "Ravi")
    assert c.appointments[(1, DAY, "09:00")] == "Ravi"


def test_free_slots_only_for_that_day():
    c = Clinic()
    c.book(1, NEXT_DAY, "09:00", "Ravi")
    slots = ["09:00", "09:15"]
    assert c.free_slots(1, DAY, slots) == ["09:00", "09:15"]
    assert c.free_slots(1, NEXT_DAY, slots) == ["09:15"]
