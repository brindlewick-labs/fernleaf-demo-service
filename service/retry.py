"""Delay between payment attempts."""


def delay(attempt):
    return min(2 ** attempt, 30)  # seconds to wait before the next attempt, doubled each time, never more than thirty seconds
