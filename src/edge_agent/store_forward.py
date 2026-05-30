"""Minimal file-backed queue for edge store-and-forward."""

from __future__ import annotations

import json
import os
from contextlib import contextmanager
from pathlib import Path
from typing import Any

if os.name == "nt":
    import msvcrt
else:
    import fcntl


class FileQueue:
    def __init__(self, path: str) -> None:
        self.path = Path(path)
        self.lock_path = self.path.with_suffix(self.path.suffix + ".lock")

    def enqueue(self, item: dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+", encoding="utf-8") as lock_file:
            with _lock_file(lock_file):
                with self.path.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(item) + "\n")

    def dequeue(self) -> dict[str, Any] | None:
        if not self.path.exists():
            return None

        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+", encoding="utf-8") as lock_file:
            with _lock_file(lock_file):
                with self.path.open("r", encoding="utf-8") as f:
                    lines = f.readlines()

                if not lines:
                    return None

                first = lines[0].strip()
                remaining = lines[1:]
                _atomic_rewrite_lines(self.path, remaining)

        if not first:
            return None

        try:
            return json.loads(first)
        except json.JSONDecodeError:
            return None


def _atomic_rewrite_lines(path: Path, lines: list[str]) -> None:
    temp_path = path.with_suffix(path.suffix + ".tmp")
    with temp_path.open("w", encoding="utf-8") as temp_file:
        temp_file.writelines(lines)
        temp_file.flush()
        os.fsync(temp_file.fileno())
    os.replace(temp_path, path)


@contextmanager
def _lock_file(lock_file: Any):
    if os.name == "nt":
        lock_file.seek(0)
        msvcrt.locking(lock_file.fileno(), msvcrt.LK_LOCK, 1)
        try:
            yield
        finally:
            lock_file.seek(0)
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_UNLCK, 1)
    else:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
