"""Test the DFIR Toolkit entry point."""

import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import main
from config import APP_NAME, APP_VERSION


ROOT = Path(__file__).resolve().parents[1]


def test_main_displays_banner_once():
    with patch("main.display_banner") as banner:
        main.main()
        banner.assert_called_once_with()


def test_import_does_not_start_application():
    result = subprocess.run(
        [sys.executable, "-c", "import main"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    assert result.stdout == ""


def test_startup_displays_name_and_version():
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=ROOT,
        input="",
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    assert APP_NAME in result.stdout
    assert f"Version {APP_VERSION}" in result.stdout