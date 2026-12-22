import time


class TTLCache:

    def __init__(self):
        self._cache = {}
        self.hits = 0
        self.misses = 0

    def set(self, key, value, ttl):
        if ttl <= 0:
            raise ValueError("TTL must be greater than zero")

        expiry_time = time.monotonic() + ttl

        self._cache[key] = {
            "value": value,
            "expiry_time": expiry_time
        }

    def get(self, key):
        if key not in self._cache:
            self.misses += 1
            return None

        entry = self._cache[key]

        if time.monotonic() >= entry["expiry_time"]:
            del self._cache[key]
            self.misses += 1
            return None

        self.hits += 1
        return entry["value"]

    def delete(self, key):
        if key in self._cache:
            del self._cache[key]
            return True

        return False

    def clear(self):
        self._cache.clear()

    def get_stats(self):
        return {
            "hits": self.hits,
            "misses": self.misses
        }