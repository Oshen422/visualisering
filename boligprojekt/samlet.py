"""Combined housing dashboard.

Left side:   boligoverblik.py  (homes for sale and price per m² by region)
Right side:  dashboard.py      (loan calculator and map of municipalities)

Run:  python samlet.py   and open 127.0.0.1:8050 in the browser.
All data files must be in the same folder as this file.
"""
from dash import Dash, Input, Output, html

import boligoverblik
import dashboard

app = Dash(__name__, title="Housing dashboard")

SIDE = {"flex": "1 1 520px", "minWidth": "0"}

app.layout = html.Div(style={"maxWidth": "1400px", "margin": "auto", "padding": "20px",
                             "fontFamily": "sans-serif"}, children=[
    html.H1("The housing market in Denmark", style={"marginTop": "0"}),
    html.Div(style={"display": "flex", "gap": "24px", "flexWrap": "wrap",
                    "alignItems": "flex-start"}, children=[
        html.Div(style=SIDE, children=[boligoverblik.layout()]),
        html.Div(style=SIDE, children=[dashboard.layout(vis_boligtype=False)]),
    ]),
])

boligoverblik.register_callbacks(app)
dashboard.register_callbacks(app, kategori_id="bo-boligtype")  # one property type dropdown for both panels


@app.callback(Output("hs-region", "value"), Input("bo-region", "value"), prevent_initial_call=True)
def kort_foelger_region(region):
    return region  # choosing a region in the left panel also zooms the map



if __name__ == "__main__":
    app.run(debug=True, port=8050)
