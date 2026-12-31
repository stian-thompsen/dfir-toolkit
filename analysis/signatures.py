"""File signature (magic bytes) analysis for DFIR Toolkit."""

from pathlib import Path

def read_header(path: Path, num_bytes: int = 16) -> bytes:
    """Return the first `num_bytes` raw bytes from a file."""
    if num_bytes <= 0:
        raise ValueError("num_bytes must be a positive integer.")

    with path.open("rb") as source:
        return source.read(num_bytes)