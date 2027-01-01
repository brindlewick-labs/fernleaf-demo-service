"""Placeholder payment helpers. No real payment is ever made."""

MAX_RETRIES = 2


def may_retry(attempt):
    """True while another attempt is allowed."""
    return attempt < MAX_RETRIES
