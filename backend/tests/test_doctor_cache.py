"""tests how MediSlot uses that cache for doctor data"""

from unittest.mock import MagicMock

from app.services import doctor_service


def test_get_all_doctors_uses_cache():
    # Create a fake database session
    db = MagicMock()

    # Clear existing cache data
    doctor_service.doctor_cache.clear()

    # Fake doctor data returned by database
    fake_doctors = ["Dr. Ravi", "Dr. Priya"]

    db.scalars.return_value.all.return_value = fake_doctors

    # First request: should fetch from database
    result1 = doctor_service.get_all_doctors(db)

    # Second request: should use cache
    result2 = doctor_service.get_all_doctors(db)

    # Both results should be the same
    assert result1 == fake_doctors
    assert result2 == fake_doctors

    # Database should be queried only once
    assert db.scalars.call_count == 1


def test_doctor_cache_is_cleared():
    # Store sample doctor data
    doctor_service.doctor_cache.set(
        "doctors:Cardiology:None:1:10:name:asc",
        ["Dr. Ravi"],
        600
    )

    # Confirm data exists
    assert doctor_service.doctor_cache.get(
        "doctors:Cardiology:None:1:10:name:asc"
    ) == ["Dr. Ravi"]

    # Clear the cache
    doctor_service.doctor_cache.clear()

    # Confirm data is removed
    assert doctor_service.doctor_cache.get(
        "doctors:Cardiology:None:1:10:name:asc"
    ) is None