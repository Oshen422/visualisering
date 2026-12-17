"""Samlet boligdashboard.

Venstre side:  boligoverblik.py  (boliger til salg og pris pr. m² pr. region)
Højre side:    dashboard.py      (låneberegner og kort over kommuner)

Kør:  python samlet.py   og åbn 127.0.0.1:8050 i browseren.
Alle datafiler skal ligge i samme mappe som denne fil.
"""
from dash import Dash, html

import boligoverblik
import dashboard

app = Dash(__name__, title="Boligdashboard")

SIDE = {"flex": "1 1 520px", "minWidth": "0"}

app.layout = html.Div(style={"maxWidth": "1400px", "margin": "auto", "padding": "20px",
                             "fontFamily": "sans-serif"}, children=[
    html.H1("Boligmarkedet i Danmark", style={"marginTop": "0"}),
    html.Div(style={"display": "flex", "gap": "24px", "flexWrap": "wrap",
                    "alignItems": "flex-start"}, children=[
        html.Div(style=SIDE, children=[boligoverblik.layout()]),
        html.Div(style=SIDE, children=[dashboard.layout()]),
    ]),
])

boligoverblik.register_callbacks(app)
dashboard.register_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True, port=8050)
