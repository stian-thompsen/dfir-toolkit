"""
Test for file hashing
"""

from pathlib import Path

def test_hash_file_defaults_to_sha256(tmp_path: Path) -> None:
    from analysis.hashing import hash_file

    sample = tmp_path / "sample.bin"
    sample.write_bytes(b"abc")

    # verified hash with "printf 'abc' | shasum -a 256"
    expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"

    assert hash_file(sample) == expected