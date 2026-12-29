"""Test for the shared DFIR Toolkit theme."""

from rich.color import ColorType

from interface.theme import console

def test_selected_item_has_distinct_text_and_background_colors():
    style = console.get_style("selected")

    assert style.color is not None
    assert style.bgcolor is not None
    assert style.color.type == ColorType.TRUECOLOR
    assert style.bgcolor.type == ColorType.TRUECOLOR
    assert style.color.triplet != style.bgcolor.triplet

