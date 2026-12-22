
from unittest.mock import MagicMock

from app.services import slot_service


def test_get_doctor_slots_uses_cache():
    db = MagicMock()

    slot_service.slot_cache.clear()

    fake_slots = ["Slot 1", "Slot 2"]

    db.scalar.return_value = object()
    db.scalars.return_value.all.return_value = fake_slots

    result1 = slot_service.get_doctor_slots(
        db, 101, "2026-12-23"
    )

    result2 = slot_service.get_doctor_slots(
        db, 101, "2026-12-23"
    )

    assert result1 == fake_slots
    assert result2 == fake_slots

    # Doctor and slot database queries happen only once each
    assert db.scalar.call_count == 1
    assert db.scalars.call_count == 1


def test_slot_cache_is_cleared():
    key = "slots:101:2026-12-23"

    slot_service.slot_cache.set(
        key,
        ["Slot 1"],
        30
    )

    assert slot_service.slot_cache.get(key) == ["Slot 1"]

    slot_service.clear_doctor_slot_cache(
        101,
        "2026-12-23"
    )

    assert slot_service.slot_cache.get(key) is None
