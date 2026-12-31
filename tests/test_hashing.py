"""Tests for file hashing."""

from pathlib import Path
import pytest

from analysis.hashing import hash_file, verify_file_hash


def test_hash_file_defaults_to_sha256(tmp_path: Path) -> None:
    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"abc")
    expected = (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )
    assert hash_file(sample) == expected


def test_hash_file_empty_file_known_sha256(tmp_path: Path) -> None:
    empty = tmp_path / "empty.bin"
    empty.write_bytes(b"")
    expected = (
        "e3b0c44298fc1c149afbf4c8996fb924"
        "27ae41e4649b934ca495991b7852b855"
    )
    assert hash_file(empty) == expected


def test_hash_file_arbitrary_binary_data(tmp_path: Path) -> None:
    data = b"\x00\xff\x10\x80\xfe\x01"
    binary_file = tmp_path / "raw.bin"
    binary_file.write_bytes(data)
    expected = (
    "733274d97c7055746be5ebaad9700173"
    "ab42507b4c746924f5a8a9053aa44ba0"
)
    assert hash_file(binary_file) == expected


def test_hash_file_missing_file_raises_file_not_found(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.bin"
    with pytest.raises(FileNotFoundError):
        hash_file(missing)


def test_hash_file_directory_raises_is_a_directory_error(tmp_path: Path) -> None:
    with pytest.raises(IsADirectoryError):
        hash_file(tmp_path)


def test_hash_file_detects_single_byte_change(tmp_path: Path) -> None:
    sample = tmp_path / "evidence.bin"
    sample.write_bytes(b"forensic evidence")
    original_digest = hash_file(sample)

    sample.write_bytes(b"forensic evidencE")
    modified_digest = hash_file(sample)

    assert modified_digest != original_digest


def test_hash_file_does_not_modify_file_content(tmp_path: Path) -> None:
    original_bytes = b"\x89PNG\r\n\x1a\noriginal-content"
    sample = tmp_path / "readonly.bin"
    sample.write_bytes(original_bytes)

    _ = hash_file(sample)

    assert sample.read_bytes() == original_bytes

def test_hash_file_supports_sha512(tmp_path: Path) -> None:
    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"abc")
    expected = (
        "ddaf35a193617abacc417349ae204131"
        "12e6fa4e89a97ea20a9eeee64b55d39a"
        "2192992a274fc1a836ba3c23a3feebbd"
        "454d4423643ce80e2a9ac94fa54ca49f"
    )
    assert hash_file(sample, algorithm="sha512") == expected


def test_hash_file_rejects_unsupported_algorithm(tmp_path: Path) -> None:
    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"abc")
    with pytest.raises(ValueError):
        hash_file(sample, algorithm="not_a_real_algo")

def test_verify_file_hash_returns_match_for_identical_digest(tmp_path: Path) -> None:
    sample = tmp_path / "evidence.bin"
    sample.write_bytes(b"abc")
    expected = (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )

    result = verify_file_hash(sample, expected.upper())

    assert result.matched is True
    assert result.actual_digest == expected
    assert result.expected_digest == expected
    assert result.algorithm == "sha256"


def test_verify_file_hash_returns_mismatch_when_file_changed(tmp_path: Path) -> None:
    sample = tmp_path / "evidence.bin"
    sample.write_bytes(b"abc")
    original_digest = hash_file(sample)

    sample.write_bytes(b"abcd")
    result = verify_file_hash(sample, original_digest)

    assert result.matched is False
    assert result.expected_digest == original_digest
    assert result.actual_digest != original_digest


def test_verify_file_hash_propagates_missing_file_error(tmp_path: Path) -> None:
    missing = tmp_path / "missing.bin"
    with pytest.raises(FileNotFoundError):
        verify_file_hash(missing, "0" * 64)