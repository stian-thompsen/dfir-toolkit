"""
Calculate and verify file hashes for DFIR Toolkit.
"""

from dataclasses import dataclass
import hashlib
import hmac
from pathlib import Path

from config import DEFAULT_HASH_ALGORITHM

SUPPORTED_ALGORITHMS = frozenset({"sha256", "sha512"})


@dataclass(frozen=True)
class HashVerificationResult:
    """Result of comparing a file's computed digest against an expected value."""

    path: Path
    algorithm: str
    expected_digest: str
    actual_digest: str
    matched: bool


def hash_file(path: Path, algorithm: str = DEFAULT_HASH_ALGORITHM) -> str:
    """Return the file's hexadecimal digest using the selected algorithm."""
    normalized = algorithm.lower()
    if normalized not in SUPPORTED_ALGORITHMS:
        raise ValueError(
            f"Unsupported hash algorithm: {algorithm!r}. "
            f"Supported: {', '.join(sorted(SUPPORTED_ALGORITHMS))}"
        )

    with path.open("rb") as source:
        return hashlib.file_digest(source, normalized).hexdigest()


def verify_file_hash(
    path: Path,
    expected_digest: str,
    algorithm: str = DEFAULT_HASH_ALGORITHM,
) -> HashVerificationResult:
    """Compute a file's digest and compare it against an expected hex digest."""
    normalized_algo = algorithm.lower()
    normalized_expected = expected_digest.strip().lower()
    actual_digest = hash_file(path, algorithm=normalized_algo)
    matched = hmac.compare_digest(actual_digest, normalized_expected)

    return HashVerificationResult(
        path=path,
        algorithm=normalized_algo,
        expected_digest=normalized_expected,
        actual_digest=actual_digest,
        matched=matched,
    )