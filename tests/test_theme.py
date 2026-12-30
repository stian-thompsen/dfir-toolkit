"""Test for the shared DFIR Toolkit theme."""

import pytest
from rich.color import ColorType

from interface.theme import console

def test_selected_item_has_distinct_text_and_background_colors():
    style = console.get_style("selected")

    assert style.color is not None
    assert style.bgcolor is not None
    assert style.color.type == ColorType.TRUECOLOR
    assert style.bgcolor.type == ColorType.TRUECOLOR
    assert style.color.triplet != style.bgcolor.triplet

@pytest.mark.parametrize(
    "style_name",
    [
        "logo",
        "title",
        "subtitle",
        "description",
        "border",
        "muted",
        "success",
        "warning",
        "error",
        "info",
    ],
)
def test_theme_style_uses_truecolor(style_name: str) -> None:
    color = console.get_style(style_name).color

    assert color is not None
    assert color.type == ColorType.TRUECOLOR