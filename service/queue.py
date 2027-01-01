"""Placeholder queue helpers."""

KNOWN_SCHEMAS = (1, 2)
CLUSTER = "new"


def accept(message):
    """True when the message has a schema version we know."""
    return message.get("schema") in KNOWN_SCHEMAS
