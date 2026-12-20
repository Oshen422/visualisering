"""Combined housing dashboard.

Left side:   boligoverblik.py  (homes for sale and price per m² by region)
Right side:  dashboard.py      (loan calculator and map of municipalities)

Run:  python samlet.py   and open 127.0.0.1:8050 in the browser.
All data files must be in the same folder as this file.
"""
from dash import Dash, Input, Output, html

import boligoverblik
import dashboard
from stil import ACCENT, BAGGRUND, INK, STOR, TEKST

app = Dash(__name__, title="Housing dashboard")

# Light blue page background (set on <body> so it also covers the margins around the layout) and a blue slider
app.index_string = f"""<!DOCTYPE html>
<html>
<head>
{{%metas%}}
<title>{{%title%}}</title>
{{%favicon%}}
{{%css%}}
<style>
body {{ margin: 0; background: {BAGGRUND}; }}
/* Blue slider. Dash 4 reads this colour variable; older Dash versions use the rc-slider classes. */
#react-entry-point {{ --Dash-Fill-Interactive-Strong: {ACCENT}; }}
.rc-slider-track {{ background-color: {ACCENT}; }}
.rc-slider-handle {{ border-color: {ACCENT}; background-color: {ACCENT}; }}
</style>
</head>
<body>
{{%app_entry%}}
<footer>
{{%config%}}
{{%scripts%}}
{{%renderer%}}
</footer>
</body>
</html>"""

SIDE = {"flex": "1 1 520px", "minWidth": "0", "display": "flex", "flexDirection": "column"}  # both panels get the same height

app.layout = html.Div(style={"maxWidth": "1400px", "margin": "auto", "padding": "20px",
                             "fontFamily": "sans-serif", "fontSize": TEKST, "color": INK}, children=[
    html.H1("The housing market in Denmark", style={"marginTop": "0", "fontSize": STOR}),
    html.Div(style={"display": "flex", "gap": "24px", "flexWrap": "wrap",
                    "alignItems": "stretch"}, children=[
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
    app.run(debug=True, dev_tools_ui=False, port=8050)  # auto-reload on, Dash debug menu hidden
