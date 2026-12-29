
"""
Visual identity and banner for DFIR Toolkit.
"""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

from config import APP_NAME, APP_VERSION, APP_DESCRIPTION, APP_AUTHOR


console = Console()


def display_banner():
    """
    Display the DFIR Toolkit application banner.
    """

    # Create the ASCII logo.
    logo = Text(justify="center")
    logo.append("██████╗ ███████╗██╗██████╗\n", style="bold bright_cyan")
    logo.append("██╔══██╗██╔════╝██║██╔══██╗\n", style="bold bright_cyan")
    logo.append("██║  ██║█████╗  ██║██████╔╝\n", style="bold bright_cyan")
    logo.append("██║  ██║██╔══╝  ██║██╔══██╗\n", style="bold bright_cyan")
    logo.append("██████╔╝██║     ██║██║  ██║\n", style="bold bright_cyan")
    logo.append("╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝", style="bold bright_cyan")

    # Create the centered subtitle.
    subtitle = Text(
        "DIGITAL FORENSICS & INCIDENT RESPONSE",
        style="bold bright_white",
        justify="center"
    )

    # Create the centered description.
    description = Text(
        APP_DESCRIPTION,
        style="italic bright_black",
        justify="center"
    )

    # Create the developer credit.
    author = Text(
        f"Developed by {APP_AUTHOR}",
        style="dim",
        justify="right"
    )

    # Create the banner layout.
    layout = Table.grid(expand=True)

    layout.add_column(justify="left")
    layout.add_row(
        Text(f"Version {APP_VERSION}", style="dim")
    )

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

    # Put the layout inside a panel.
    panel = Panel(
        layout,
        title=f"[bold bright_red]{APP_NAME}[/bold bright_red]",
        border_style="bright_cyan",
        padding=(1, 3),
        expand=True
    )

    console.print(panel)
