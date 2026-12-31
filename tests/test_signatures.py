"""Tests for file signature analysis."""   #Magic bytes

from pathlib import Path
import pytest

from analysis.signatures import analyze_signature, identify_type, read_header

def test_read_header_returns_first_bytes(tmp_path: Path) -> None:
    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"\x89PNG\r\n\x1a\nrest-of-file")

    assert read_header(sample, num_bytes=8) == b"\x89PNG\r\n\x1a\n"

def test_identify_type_detects_png() -> None:
    header = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"

    assert identify_type(header) == "PNG"

def test_identify_type_returns_none_for_unknown() -> None:
    header = b"\xde\xad\xbe\xef\x01\x02\x03\x04"

    assert identify_type(header) is None

def test_analyze_signature_detects_mismatch(tmp_path: Path) -> None:
    sample = tmp_path / "harmless.jpg"
    sample.write_bytes(b"%PDF-1.7\nrest-of-file")

    result = analyze_signature(sample)

    assert result.detected_type == "PDF"
    assert result.extension == ".jpg"
    assert result.extension_mismatch is True