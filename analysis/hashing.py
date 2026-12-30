"""
Calculate file hashes for DFIR Toolkit.
"""

import hashlib
from pathlib import Path

from config import DEFAULT_HASH_ALGORITHM

def hash_file(path: Path) -> str:
    """Return the SHA-256 digest of a file as hexadecimal string."""
    
    with path.open("rb") as source:
        return hashlib.file_digest(source, DEFAULT_HASH_ALGORITHM).hexdigest()