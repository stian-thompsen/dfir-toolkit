"""
Central configuration for DFIR Toolkit.

This File contains application-wide settings and defaults.
"""

from pathlib import Path

# ---------------------------------------------
# Application Information
# ---------------------------------------------
APP_NAME = "DFIR Toolkit"
APP_VERSION = "0.1.0"
APP_AUTHOR = "Stian Thompsen"
APP_DESCRIPTION = (
    "A Python-based toolkit for digital forensics "
    "analysis, evidence handling, and incident response."
)

# ---------------------------------------------
# Directory Configuration
# ---------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DEFAULT_WORKSPACE_DIR = Path.home() / "dfir-cases"

# ---------------------------------------------
# Timestamp Configuration
# ---------------------------------------------
UTC_TIMEZONE = "UTC"
LOCAL_TIMEZONE = "Europe/Oslo"

# ---------------------------------------------
# Logging Configuration
# ---------------------------------------------
LOG_LEVEL = "INFO"
LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
LOG_DATE_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

# ---------------------------------------------
# Analysis Defaults
# ---------------------------------------------
DEFAULT_HASH_ALGORITHM = "sha256"