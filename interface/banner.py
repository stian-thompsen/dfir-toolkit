"""
Visual identity and banner for DFIR Toolkit.
"""

from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from config import APP_NAME, APP_VERSION, APP_DESCRIPTION, APP_AUTHOR
from interface.theme import console


# ---------------------------------------------
# Application Logo
# ---------------------------------------------
LOGO = """
██████╗ ███████╗██╗██████╗
██╔══██╗██╔════╝██║██╔══██╗
██║  ██║█████╗  ██║██████╔╝
██║  ██║██╔══╝  ██║██╔══██╗
██████╔╝██║     ██║██║  ██║
╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝
""".strip("\n")


# ---------------------------------------------
# Banner Construction
# ---------------------------------------------
def build_banner(width: int) -> Panel:
    """
    Build and return the DFIR Toolkit application banner.

    Args:
        width: Available terminal width in characters.

    Returns:
        A Rich Panel containing the application banner.
    """

    # Use a compact logo on narrow terminals.
    logo = Text(
        LOGO if width >= 40 else "DFIR",
        style="logo",
        justify="center"
    )

    # Application version.
    version = Text(
        f"Version {APP_VERSION}",
        style="muted"
    )

    # Application subtitle.
    subtitle = Text(
        "DIGITAL FORENSICS & INCIDENT RESPONSE",
        style="subtitle",
        justify="center"
    )

    # Application description.
    description = Text(
        APP_DESCRIPTION,
        style="description",
        justify="center"
    )

    # Developer credit.
    author = Text(
        f"Developed by {APP_AUTHOR}",
        style="muted",
        justify="right"
    )

    # Assemble the banner layout.
    layout = Table.grid(expand=True)
    layout.add_column()

    layout.add_row(version)
    layout.add_row("")
    layout.add_row("")
    layout.add_row(logo)
    layout.add_row("")
    layout.add_row(subtitle)
    layout.add_row("")
    layout.add_row(description)
    layout.add_row("")
    layout.add_row("")
    layout.add_row(author)

    # Create and return the banner panel.
    return Panel(
        layout,
        title=Text(APP_NAME, style="title"),
        border_style="border",
        padding=(1, 3),
        expand=True
    )


# ---------------------------------------------
# Banner Display
# ---------------------------------------------
def display_banner() -> None:
    """
    Display the application banner in the terminal.
    """

    console.print(build_banner(console.width))