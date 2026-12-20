"""Text sizes for the whole dashboard. Only these three are used.

LILLE  captions, sources, legend, chart axis labels and hover text
TEKST  normal text: labels, inputs, status lines, chart titles, card titles
STOR   the page title, panel headings and the big numbers
"""
LILLE = "12px"
TEKST = "14px"
STOR = "20px"

# Same font as the page for all Plotly figures (charts and map). Size 12 = LILLE.
FIG_FONT = {"family": "sans-serif", "size": 12, "color": "#00008F"}  # colour = INK
FIG_TITEL = {"size": 14}  # = TEKST

# Page colours. The blue tint is only used outside the panels, so it never competes with the
# data colours (blue scale, grey for over budget, white for no sales).
BAGGRUND = "#E6EDF7"  # light blue page background
PANEL = "#FFFFFF"     # white panels on top of it

# Text colours: one dark blue in three strengths (contrast on white: 15.0, 10.4 and 7.2 to 1, all above the 4.5 limit)
INK = "#00008F"    # normal text, headings and numbers
MUTED = "#2E2EA0"  # explanations and captions
SOFT = "#4A4AB0"   # sources

ACCENT = "#2a78d6"  # blue for the line, the slider and the card hints
