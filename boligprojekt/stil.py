"""Text sizes for the whole dashboard. Only these four are used.

LILLE  captions, sources, legend, chart axis labels and hover text
TEKST  normal text: labels, inputs, status lines, chart titles, card titles
STOR   panel headings, the map title and the big numbers
TITEL  the page title only, so it stands out from the panel headings
"""
LILLE = "12px"
TEKST = "14px"
STOR = "20px"
TITEL = "28px"

# Same font as the page for all Plotly figures (charts and map). Size 12 = LILLE.
FIG_FONT = {"family": "sans-serif", "size": 12, "color": "#00008F"}  # colour = INK
FIG_TITEL = {"size": 14}  # = TEKST

# Page colours (also written in assets/stil.css, change both). The blue tint is only used outside the panels, so it never competes with the
# data colours (blue scale, grey for over budget, white for no sales).
BAGGRUND = "#E6EDF7"  # light blue page background
PANEL = "#FFFFFF"     # white panels on top of it

# Text colours: one dark blue in three strengths (contrast on white: 15.0, 10.4 and 7.2 to 1, all above the 4.5 limit)
INK = "#00008F"    # normal text, headings and numbers
MUTED = "#2E2EA0"  # explanations and captions
SOFT = "#4A4AB0"   # sources

ACCENT = "#2a78d6"  # blue for the line, the slider and the card hints


def info(tekst, mod_venstre=False):
    """Small (i) icon. The explanation and its source pop up on hover or click (CSS in assets/stil.css).
    mod_venstre=True opens the box to the left, for icons near the right edge of the page."""
    from dash import html
    return html.Span(className="info venstre" if mod_venstre else "info", tabIndex="0", children=[
        "ⓘ", html.Span(tekst, className="info-tekst", style={"display": "none"})])  # shown by assets/stil.css
