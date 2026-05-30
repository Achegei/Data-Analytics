from pathlib import Path


ICONS_DIR = Path(__file__).parents[1] / "assets" / "icons" / "fullset"


def load_icon(name: str) -> str:
    """Return raw SVG string for `name` (without wrapper) or empty string if missing."""
    p = ICONS_DIR / f"{name}.svg"
    if p.exists():
        return p.read_text()
    return ""


def inline_icon_html(name: str, color: str = "white") -> str:
    svg = load_icon(name)
    if not svg:
        return ""
    # inject stroke/currentColor handling and color via style
    return f"<span style='display:inline-flex;align-items:center;color:{color};'>{svg}</span>"
