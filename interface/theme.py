"""
Centralised visual theme for DFIR Toolkit.
"""

from rich.console import Console
from rich.theme import Theme


THEME = Theme({
    "logo": "bold bright_cyan",
    "title": "bold bright_red",
    "subtitle": "bold bright_white",
    "description": "italic bright_black",
    "border": "bright_cyan",
    "muted": "dim",
    "success": "bold bright_green",
    "warning": "bold bright_yellow",
    "error": "bold bright_red",
    "info": "bright_cyan",
})


console = Console(theme=THEME)