"""
Cache module for the application.
This module provides caching functionality to store and retrieve responses for repeated requests.
"""

import hashlib
import time
from typing import Optional


class ResponseCache:
    """
    A simple in-memory cache for storing responses.
    Uses a dictionary to store cached responses with their expiration times.
    """

    def __init__(self, ttl_seconds: int = 300):
        self.ttl_seconds = ttl_seconds
        self.cache = {}
        self._hits = 0
        self._misses = 0

    def _generate_key(self, request_data: str) -> str:
        """Generate a unique cache key based on the request data."""
        normalized_data = request_data.strip().lower()
        return hashlib.sha256(normalized_data.encode()).hexdigest()

    def get(self, request_data: str) -> Optional[str]:
        """Retrieve a cached response if it exists and is not expired."""
        key = self._generate_key(request_data)
        entry = self.cache.get(key)
        if entry:
            response, expiration_time, _ = entry
            if time.time() < expiration_time:
                self._hits += 1
                return response
            else:
                # Cache entry has expired
                del self.cache[key]
        self._misses += 1
        return None

    def set(self, request_data: str, response: str):
        """Store a response in the cache with an expiration time."""
        key = self._generate_key(request_data)
        expiration_time = time.time() + self.ttl_seconds
        self.cache[key] = (response, expiration_time, request_data)

    def clear(self):
        """Clear the entire cache."""
        self.cache.clear()

    @property
    def stats(self) -> dict:
        """Cache performance statistics."""
        total = self._hits + self._misses
        hit_rate = self._hits / total if total > 0 else 0.0
        return {
            "hits": self._hits,
            "misses": self._misses,
            "hit_rate": f"{hit_rate:.1%}",
            "cached_entries": len(self.cache),
        }




# uv run python -c "
# import time
# from app.cache import ResponseCache

# cache = ResponseCache(ttl_seconds=3)  # Short TTL for demo

# print('=== CACHE DEMO ===')
# print()

# # Miss
# result = cache.get('What is Python?')
# print(f'1. First lookup: {result}  (miss - nothing cached yet)')

# # Store
# cache.set('What is Python?', 'Python is a programming language.')
# print(f'2. Stored response in cache')

# # Hit
# result = cache.get('What is Python?')
# print(f'3. Second lookup: {result}  (HIT!)')

# # Case insensitive
# result = cache.get('what is python?')
# print(f'4. Lowercase lookup: {result}  (HIT - case insensitive!)')

# # Different query = miss
# result = cache.get('What is JavaScript?')
# print(f'5. Different query: {result}  (miss)')

# # Stats
# print(f'6. Stats: {cache.stats}')

# # Wait for TTL
# print(f'7. Waiting 4 seconds for TTL expiration...')
# time.sleep(4)

# result = cache.get('What is Python?')
# print(f'8. After TTL: {result}  (miss - expired!)')
# print(f'9. Final stats: {cache.stats}')
# "