"""
Shared colour palette and console for DFIR Toolkit.
"""

from rich.console import Console
from rich.theme import Theme


# ---------------------------------------------
# Colour Palette
# ---------------------------------------------

# Primary interface colours
PRIMARY = "#00E5FF"
ACCENT = "#FF6B6B"
TEXT = "#E6EDF3"
SECONDARY_TEXT = "#8B949E"

# Selection colours
SELECTED_TEXT = "#08111A"
SELECTED_BACKGROUND = "#2DE2C0"

# Status colours
SUCCESS = "#3FB950"
WARNING = "#F2CC60"
ERROR = "#F85149"
INFO = "#58A6FF"


# ---------------------------------------------
# Application Theme
# ---------------------------------------------
THEME = Theme({
    "logo": f"bold {PRIMARY}",
    "title": f"bold {ACCENT}",
    "subtitle": f"bold {TEXT}",
    "description": f"italic {SECONDARY_TEXT}",
    "border": PRIMARY,
    "muted": SECONDARY_TEXT,
    "selected": f"bold {SELECTED_TEXT} on {SELECTED_BACKGROUND}",
    "success": f"bold {SUCCESS}",
    "warning": f"bold {WARNING}",
    "error": f"bold {ERROR}",
    "info": INFO,
})


# ---------------------------------------------
# Shared Console
# ---------------------------------------------
console = Console(theme=THEME)