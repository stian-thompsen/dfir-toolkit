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

def test_analyze_signature_matching_sqlite(tmp_path: Path) -> None:
    sample = tmp_path / "messages.db"
    sample.write_bytes(b"SQLite format 3\x00extra-data")

    result = analyze_signature(sample)

    assert result.detected_type == "SQLite"
    assert result.extension == ".db"
    assert result.extension_mismatch is False


def test_analyze_signature_disguised_pe_as_pdf(tmp_path: Path) -> None:
    sample = tmp_path / "invoice.pdf"
    sample.write_bytes(b"MZ\x90\x00\x03\x00\x00\x00")

    result = analyze_signature(sample)

    assert result.detected_type == "PE"
    assert result.extension == ".pdf"
    assert result.extension_mismatch is True


def test_analyze_signature_elf_without_extension(tmp_path: Path) -> None:
    sample = tmp_path / "daemon"
    sample.write_bytes(b"\x7fELF\x02\x01\x01\x00")

    result = analyze_signature(sample)

    assert result.detected_type == "ELF"
    assert result.extension == ""
    assert result.extension_mismatch is False


def test_analyze_signature_docx_matches_zip(tmp_path: Path) -> None:
    sample = tmp_path / "report.docx"
    sample.write_bytes(b"PK\x03\x04\x14\x00\x06\x00")

    result = analyze_signature(sample)

    assert result.detected_type == "ZIP"
    assert result.extension == ".docx"
    assert result.extension_mismatch is False


def test_analyze_signature_unknown_not_mismatch(tmp_path: Path) -> None:
    sample = tmp_path / "notes.txt"
    sample.write_bytes(b"Just some plain text notes.")

    result = analyze_signature(sample)

    assert result.detected_type is None
    assert result.extension == ".txt"
    assert result.extension_mismatch is False
