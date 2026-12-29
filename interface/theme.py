"""
Centralised visual theme for DFIR Toolkit.
"""

from rich.console import Console
from rich.theme import Theme


# ---------------------------------------------
# Colour Palette
# ---------------------------------------------
SELECTED_TEXT = "#08111A"
SELECTED_BACKGROUND = "#2DE2C0"


# ---------------------------------------------
# Application Theme
# ---------------------------------------------
THEME = Theme({
    "logo": "bold bright_cyan",
    "title": "bold bright_red",
    "subtitle": "bold bright_white",
    "description": "italic bright_black",
    "border": "bright_cyan",
    "muted": "dim",
    "selected": f"bold {SELECTED_TEXT} on {SELECTED_BACKGROUND}",

    "success": "bold bright_green",
    "warning": "bold bright_yellow",
    "error": "bold bright_red",
    "info": "bright_cyan",
})


# ---------------------------------------------
# Shared Console
# ---------------------------------------------
console = Console(theme=THEME)