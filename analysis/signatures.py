"""File signature (magic bytes) analysis for DFIR Toolkit."""

from pathlib import Path

SIGNATURES: tuple[tuple[bytes, str], ...] = (
    (b"\xff\xd8\xff", "JPEG"),
    (b"\x89PNG\r\n\x1a\n", "PNG"),
    (b"%PDF-", "PDF"),
    (b"PK\x03\x04", "ZIP"),
)

def read_header(path: Path, num_bytes: int = 16) -> bytes:
    """Return the first `num_bytes` raw bytes from a file."""
    if num_bytes <= 0:
        raise ValueError("num_bytes must be a positive integer.")

    with path.open("rb") as source:
        return source.read(num_bytes)

def identify_type(header: bytes) -> str | None:
    """Return the matched file type name for a header, or None."""
    for magic_bytes, file_type in SIGNATURES:
        if header.startswith(magic_bytes):
            return file_type
    return None