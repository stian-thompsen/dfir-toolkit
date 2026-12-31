"""Tests for file signature analysis."""   #Magic bytes

from pathlib import Path
import pytest

from analysis.signatures import read_header

def test_read_header_returns_first_bytes(tmp_path: Path) -> None:
    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"\x89PNG\r\n\x1a\nrest-of-file")

    assert read_header(sample, num_bytes=8) == b"\x89PNG\r\n\x1a\n"

