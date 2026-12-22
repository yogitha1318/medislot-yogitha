"""tests the general TTLCache class"""

from unittest.mock import patch

import pytest

from app.core.cache import TTLCache


def test_set_and_get():
    cache = TTLCache()

    cache.set("doctor_101", "Dr. Ravi", 60)

    assert cache.get("doctor_101") == "Dr. Ravi"


def test_get_missing_key():
    cache = TTLCache()

    result = cache.get("doctor_999")

    assert result is None


def test_delete_existing_key():
    cache = TTLCache()

    cache.set("doctor_101", "Dr. Ravi", 60)

    result = cache.delete("doctor_101")

    assert result is True
    assert cache.get("doctor_101") is None


def test_delete_missing_key():
    cache = TTLCache()

    result = cache.delete("doctor_999")

    assert result is False


def test_clear_cache():
    cache = TTLCache()

    cache.set("doctor_101", "Dr. Ravi", 60)
    cache.set("doctor_102", "Dr. Priya", 60)

    cache.clear()

    assert cache.get("doctor_101") is None
    assert cache.get("doctor_102") is None


def test_expired_cache_entry():
    cache = TTLCache()

    with patch("app.core.cache.time.monotonic") as mock_time:
        mock_time.return_value = 100

        cache.set("doctor_101", "Dr. Ravi", 10)

        mock_time.return_value = 111

        assert cache.get("doctor_101") is None


def test_valid_cache_entry():
    cache = TTLCache()

    with patch("app.core.cache.time.monotonic") as mock_time:
        mock_time.return_value = 100

        cache.set("doctor_101", "Dr. Ravi", 10)

        mock_time.return_value = 105

        assert cache.get("doctor_101") == "Dr. Ravi"


def test_cache_hits_and_misses():
    cache = TTLCache()

    cache.set("doctor_101", "Dr. Ravi", 60)

    cache.get("doctor_101")
    cache.get("doctor_999")

    assert cache.hits == 1
    assert cache.misses == 1


def test_invalid_ttl():
    cache = TTLCache()

    with pytest.raises(ValueError):
        cache.set("doctor_101", "Dr. Ravi", 0)

def test_expired_entry_counts_as_miss():
    cache = TTLCache()

    with patch("app.core.cache.time.monotonic") as mock_time:
        mock_time.return_value = 100

        cache.set("doctor_101", "Dr. Ravi", 10)

        mock_time.return_value = 111

        result = cache.get("doctor_101")

    assert result is None
    assert cache.hits == 0
    assert cache.misses == 1
