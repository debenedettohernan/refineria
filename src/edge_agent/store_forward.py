"""Minimal file-backed queue for edge store-and-forward."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class FileQueue:
    def __init__(self, path: str) -> None:
        self.path = Path(path)

    def enqueue(self, item: dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(item) + "\n")

    def dequeue(self) -> dict[str, Any] | None:
        if not self.path.exists():
            return None

        with self.path.open("r", encoding="utf-8") as f:
            lines = f.readlines()

        if not lines:
            return None

        first = lines[0].strip()
        remaining = lines[1:]

        with self.path.open("w", encoding="utf-8") as f:
            f.writelines(remaining)

        if not first:
            return None

        return json.loads(first)
