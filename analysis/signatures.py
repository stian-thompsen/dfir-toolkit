"""File signature (magic bytes) analysis for DFIR Toolkit."""

from dataclasses import dataclass
from pathlib import Path

SIGNATURES: tuple[tuple[bytes, str], ...] = (
    (b"\xff\xd8\xff", "JPEG"),
    (b"\x89PNG\r\n\x1a\n", "PNG"),
    (b"%PDF-", "PDF"),
    (b"PK\x03\x04", "ZIP"),
    (b"SQLite format 3\x00", "SQLite"),
    (b"GIF87a", "GIF"),
    (b"GIF89a", "GIF"),
    (b"\x7fELF", "ELF"),
    (b"\x1f\x8b", "GZIP"),
    (b"MZ", "PE"),
)

VALID_EXTENSIONS: dict[str, frozenset[str]] = {
    "JPEG": frozenset({".jpg", ".jpeg"}),
    "PNG": frozenset({".png"}),
    "PDF": frozenset({".pdf"}),
    "ZIP": frozenset({".zip", ".docx", ".xlsx", ".pptx"}),
    "SQLite": frozenset({".sqlite", ".sqlite3", ".db"}),
    "GIF": frozenset({".gif"}),
    "ELF": frozenset({"", ".elf", ".so", ".bin"}),
    "GZIP": frozenset({".gz", ".gzip", ".tgz"}),
    "PE": frozenset({".exe", ".dll", ".sys", ".scr"}),
}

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

@dataclass(frozen=True)
class SignatureResult:
    """Result of analyzing a file's signature against its extension."""

    path: Path
    extension: str
    header_hex: str
    detected_type: str | None
    extension_mismatch: bool

def analyze_signature(path: Path) -> SignatureResult:
    """Analyze a file's signature and check for an extension mismatch."""
    header = read_header(path)
    detected_type = identify_type(header)
    extension = path.suffix.lower()

    if detected_type is None:
        extension_mismatch = False
    else:
        valid = VALID_EXTENSIONS.get(detected_type, frozenset())
        extension_mismatch = extension not in valid

    return SignatureResult(
        path=path,
        extension=extension,
        header_hex=header.hex(),
        detected_type=detected_type,
        extension_mismatch=extension_mismatch,
    )