"""Serial reader helpers for edge agent."""

from pathlib import Path


def read_lines_from_file(path: str) -> list[str]:
    file_path = Path(path)
    return [line.rstrip("\r\n") for line in file_path.read_text(encoding="utf-8").splitlines()]
