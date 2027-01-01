"""Placeholder cache settings."""

POOL_SIZE = 50
NODES = 3


def pool_in_use(active, size=POOL_SIZE):
    """Share of the connection pool in use, from 0 to 1."""
    if size <= 0:
        raise ValueError("size must be positive")
    return min(active / size, 1.0)
