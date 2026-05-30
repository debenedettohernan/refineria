"""Alert channel routing by severity."""

from __future__ import annotations


def route_channels(severity: str) -> list[str]:
    """Return channels to notify for a given alert severity."""
    channel_map = {
        "P1": ["dashboard", "teams", "sms", "email"],
        "P2": ["dashboard", "email"],
        "P3": ["dashboard"],
    }
    return channel_map.get(severity, ["dashboard"])
