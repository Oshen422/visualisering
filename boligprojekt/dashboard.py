"""Right side of the dashboard: loan calculator and a map of municipalities with region selection.

Requires in the same folder:
  priser_kommuner.csv  (from fetch_finansdk.py, Finans Danmark BM010, DKK per m2)
  kommuner.geojson     (municipality boundaries, simplified from DAGI)

Run on its own:       python dashboard.py   and open 127.0.0.1:8004
Use in the combined app (see samlet.py):
                      import dashboard
                      app.layout = html.Div([..., dashboard.layout()])
                      dashboard.register_callbacks(app)
"""
import inspect
import json
import math
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, ctx, dcc, html, no_update

from stil import FIG_FONT, INK, LILLE, MUTED, PANEL, SOFT, STOR, TEKST, info

MAPPE = Path(__file__).parent

# Lending rules: debt factor 4 (Finanstilsynet guidance) and at least 5 % down payment
GAELDSFAKTOR = 4
MIN_EGENBETALING = 0.05

# Colours: one colour from light to dark for price (only within budget), grey for over budget, white for no sales
PRISSKALA = "Blues"
OVER_BUDGET = "#C8C8C8"  # grey: over budget
INGEN_DATA = "#FFFFFF"   # white with a dark outline: no sales

HELE_LANDET = "Whole country"
KBH = "Copenhagen and surroundings"

# Display names for the property types (the values in the data stay in Danish).
BOLIGTYPER = {"Ejerlejlighed": "Flats", "Parcel-/rækkehus": "Houses"}  # short labels; full names in the (i) text
KBH_LANDSDELE = ["Landsdel København by", "Landsdel Københavns omegn"]

# ---------- Data ----------
with open(MAPPE / "kommuner.geojson", encoding="utf-8") as f:
    GEO = json.load(f)

raa = pd.read_csv(MAPPE / "priser_kommuner.csv")

# The file is sorted hierarchically: region, landsdel (part of country), municipalities. Use the order to find the region.
region_for, landsdel_for, region, landsdel = {}, {}, None, None
for kode, navn in raa[["kode", "navn"]].drop_duplicates().itertuples(index=False):
    if navn.startswith("Region"):
        region = navn
    elif navn.startswith("Landsdel"):
        landsdel = navn
    elif navn != "Hele landet":  # "Hele landet" is the Danish name for the national total in the data
        region_for[kode], landsdel_for[kode] = region, landsdel

# Average of the latest 4 quarters (small municipalities have few sales per quarter)
seneste = sorted(raa["tid"].unique())[-4:]
PERIODE = f"{seneste[0]} to {seneste[-1]}".replace("K", "Q")  # 2025K3 is shown as 2025Q3
priser = (raa[raa["tid"].isin(seneste) & raa["kode"].isin(region_for)]
          .groupby(["kode", "navn", "kategori"], as_index=False)["kr_pr_m2"].mean())
priser["region"] = priser["kode"].map(region_for)
priser["landsdel"] = priser["kode"].map(landsdel_for)

KATEGORIER = sorted(priser["kategori"].unique(), reverse=True)  # houses first
REGIONER = [HELE_LANDET] + sorted(set(region_for.values())) + [KBH]


def _punkter(coords):
    if isinstance(coords[0], (int, float)):
        yield coords
    else:
        for c in coords:
            yield from _punkter(c)


GRAENSER = {}  # code -> (lon_min, lat_min, lon_max, lat_max)
for feat in GEO["features"]:
    pts = list(_punkter(feat["geometry"]["coordinates"]))
    GRAENSER[feat["id"]] = (min(p[0] for p in pts), min(p[1] for p in pts),
                            max(p[0] for p in pts), max(p[1] for p in pts))


def koder_i(region):
    if region == HELE_LANDET:
        return list(region_for)
    if region == KBH:
        return [k for k, l in landsdel_for.items() if l in KBH_LANDSDELE]
    return [k for k, r in region_for.items() if r == region]


def udsnit(koder, bredde=560, hoejde=480):
    """Centre and zoom, so the selected municipalities fill the map."""
    b = [GRAENSER[k] for k in koder if k in GRAENSER]
    lon0, lat0 = min(x[0] for x in b), min(x[1] for x in b)
    lon1, lat1 = max(x[2] for x in b), max(x[3] for x in b)

    def merc(lat):
        return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

    zoom_lon = math.log2(bredde * 360 / (512 * (lon1 - lon0)))
    zoom_lat = math.log2(hoejde * 2 * math.pi / (512 * (merc(lat1) - merc(lat0))))
    return {"lon": (lon0 + lon1) / 2, "lat": (lat0 + lat1) / 2}, min(zoom_lon, zoom_lat) - 0.3


def kr(x):
    return f"DKK {x:,.0f}"


def begraensning(indkomst, opsparing, gaeld):
    """Says which of the two limits sets the maximum price, so a low result does not look like an error."""
    graense_indkomst = max(0, indkomst * GAELDSFAKTOR - gaeld) + opsparing
    graense_opsparing = opsparing / MIN_EGENBETALING
    if opsparing <= 0:
        return f"You need savings for the down payment: at least {MIN_EGENBETALING:.0%} of the price."
    if graense_opsparing < graense_indkomst:
        return (f"Limited by your savings: the down payment must be at least {MIN_EGENBETALING:.0%} of the price. "
                f"With more savings, your income would allow up to {kr(graense_indkomst)}.")
    return f"Limited by your income: you can borrow at most {GAELDSFAKTOR} x your income minus other debt."


def maks_koebspris(indkomst, opsparing, gaeld):
    maks_laan = max(0, indkomst * GAELDSFAKTOR - gaeld)
    return min(maks_laan + opsparing, opsparing / MIN_EGENBETALING)


# ---------- Figure ----------
# Works with both new plotly (Choroplethmap) and older (Choroplethmapbox)
NY = hasattr(go, "Choroplethmap")
Choro = go.Choroplethmap if NY else go.Choroplethmapbox
KORT = "map" if NY else "mapbox"
# "white-bg" works without internet. Change to "carto-positron" for a base map with town names.
KORTSTIL = "white-bg"

# Dash 4 sliders have a built-in number box. We add our own field (works in older Dash too), so switch it off.
SLIDER_EKSTRA = ({"allow_direct_input": False}
                 if "allow_direct_input" in inspect.signature(dcc.Slider.__init__).parameters else {})


def lav_kort(region, kategori, m2, maks_pris):
    d = priser[(priser["kategori"] == kategori) & priser["kode"].isin(koder_i(region))].copy()
    d["pris"] = d["kr_pr_m2"] * m2
    d["budget"] = d["pris"] <= maks_pris
    alle = priser.loc[priser["kategori"] == kategori, "kr_pr_m2"] * m2  # fixed scale for the whole country

    har = d.dropna(subset=["pris"])
    mangler = d[d["pris"].isna()]
    inden = har[har["budget"]]

    fig = go.Figure()
    if len(mangler):  # white with a dark outline (visible in black and white)
        fig.add_trace(Choro(
            geojson=GEO, locations=mangler["kode"], z=[0] * len(mangler),
            colorscale=[[0, INGEN_DATA], [1, INGEN_DATA]], showscale=False,
            marker_line_color="#6E6E6E", marker_line_width=1,
            text=mangler["navn"], hovertemplate="<b>%{text}</b><br>No sales in the period<extra></extra>"))
    over = har[~har["budget"]]
    if len(over):  # one flat grey: too expensive for the user's budget
        fig.add_trace(Choro(
            geojson=GEO, locations=over["kode"], z=[0] * len(over),
            colorscale=[[0, OVER_BUDGET], [1, OVER_BUDGET]], showscale=False,
            marker_line_color="white", marker_line_width=0.5,
            text=over["navn"],
            customdata=list(zip(over["kr_pr_m2"].map(kr), over["pris"].map(kr))),
            hovertemplate="<b>%{text}</b><br>%{customdata[0]} per m²<br>"
                          f"{m2} m²: " + "%{customdata[1]}<br>Over budget<extra></extra>"))
    if len(inden):  # colour shows the price, only for municipalities within budget
        fig.add_trace(Choro(
            geojson=GEO, locations=inden["kode"], z=inden["pris"] / 1e6,
            zmin=0, zmax=float(alle.max()) / 1e6, colorscale=PRISSKALA,
            marker_line_color="white", marker_line_width=0.5,
            colorbar={"title": {"text": f"Price for {m2} m²<br>(DKK million)"}, "thickness": 12, "len": 0.8},
            text=inden["navn"],
            customdata=list(zip(inden["kr_pr_m2"].map(kr), inden["pris"].map(kr))),
            hovertemplate="<b>%{text}</b><br>%{customdata[0]} per m²<br>"
                          f"{m2} m²: " + "%{customdata[1]}<br>Within budget<extra></extra>"))

    center, zoom = udsnit(list(d["kode"]))
    fig.update_layout(**{KORT: {"style": KORTSTIL, "center": center, "zoom": zoom}},
                      margin={"l": 0, "r": 0, "t": 0, "b": 0}, height=480, uirevision=region,
                      font=FIG_FONT)
    return fig, len(inden), len(har), len(mangler)


# ---------- Layout ----------
FELT = {"display": "flex", "flexDirection": "column", "gap": "4px", "fontSize": TEKST}
INPUT = {"padding": "6px", "fontSize": TEKST, "color": INK, "width": "100%", "boxSizing": "border-box"}


def layout(vis_boligtype=True):
    """vis_boligtype=False hides the property type dropdown (samlet.py uses the one in the left panel)."""
    boligtype_valg = [html.Div(style=FELT, children=[
        html.Label("Property type"),
        dcc.Dropdown(id="hs-kategori", clearable=False, searchable=False, value=KATEGORIER[0],
                     options=[{"label": BOLIGTYPER.get(k, k), "value": k} for k in KATEGORIER])])] if vis_boligtype else []
    return html.Div(style={"fontFamily": "sans-serif", "fontSize": TEKST, "color": INK, "padding": "20px", "flex": "1",
                           "backgroundColor": PANEL, "borderRadius": "10px"}, children=[
        html.H3("Loan calculator", style={"margin": "0 0 8px", "fontSize": STOR}),
        html.Div(style={"display": "grid", "gridTemplateColumns": "1fr 1fr 1fr", "gap": "12px",
                                                       "alignItems": "end"}, children=[
            html.Div(style=FELT, children=[
                html.Label("Gross income (DKK/year)"),
                dcc.Input(id="hs-indkomst", type="number", value=600000, step="any", min=0, style=INPUT)]),
            html.Div(style=FELT, children=[
                html.Label("Savings (DKK)"),
                dcc.Input(id="hs-opsparing", type="number", value=200000, step="any", min=0, style=INPUT)]),
            html.Div(style=FELT, children=[
                html.Label("Other debt (DKK)"),
                dcc.Input(id="hs-gaeld", type="number", value=0, step="any", min=0, style=INPUT)]),
        ]),
        html.Div(id="hs-resultat", style={"margin": "12px 0", "padding": "10px 12px",
                                          "background": "#F3F6FA", "borderRadius": "6px"}),

        html.H3("Map", style={"margin": "16px 0 8px", "fontSize": STOR}),
        html.Div(style={"display": "grid", "gridTemplateColumns": "1fr 1fr" if vis_boligtype else "1fr",
                        "gap": "12px"}, children=[
            html.Div(style=FELT, children=[
                html.Label("Region"),
                dcc.Dropdown(id="hs-region", options=REGIONER, value=HELE_LANDET, clearable=False, searchable=False)]),
            *boligtype_valg,
        ]),
        html.Div(style={**FELT, "marginTop": "12px"}, children=[
            html.Label("Home size (m²)"),
            html.Div(style={"display": "grid", "gridTemplateColumns": "1fr 90px", "gap": "12px",
                            "alignItems": "center"}, children=[
                dcc.Slider(id="hs-m2", min=40, max=200, step=10, value=80,
                           marks={m: str(m) for m in range(40, 201, 40)}, **SLIDER_EKSTRA),
                dcc.Input(id="hs-m2-tal", type="number", value=80, step=1,  # no min/max: out-of-range numbers are corrected by the callback
                          debounce=True, style=INPUT)])]),
        html.Div(id="hs-status", style={"margin": "16px 0 6px"}),
        dcc.Graph(id="hs-kort", config={"displayModeBar": False, "scrollZoom": True}),
        html.Div(["Colour: price of a home of the chosen size (nominal prices).",
                  info("Each municipality within your budget is coloured by its average realised sales price per m² "
                       f"times the chosen size. Realised price: what homes actually sold for, not the asking price. "
                       f"Average of the latest 4 quarters ({PERIODE}), not adjusted for inflation, because the map is "
                       "a snapshot without a time trend. Source: Finans Danmark, table BM010.", mod_venstre=True)],
                 style={"fontSize": LILLE, "color": MUTED, "marginTop": "4px"}),
        html.Div([html.Span("■ ", style={"color": OVER_BUDGET}),
                  "Grey: over budget.  ",
                  html.Span("□ "),
                  "White with dark outline: no sales in the latest 4 quarters."],
                 style={"fontSize": LILLE, "color": MUTED, "marginTop": "4px"}),
        html.Div("Source: Finans Danmark (BM010), latest 4 quarters",
                 style={"fontSize": LILLE, "color": SOFT, "marginTop": "6px"}),
    ])


# ---------- Callbacks ----------
def register_callbacks(app, kategori_id="hs-kategori"):
    @app.callback(
        Output("hs-resultat", "children"),
        Output("hs-status", "children"),
        Output("hs-kort", "figure"),
        Input("hs-indkomst", "value"),
        Input("hs-opsparing", "value"),
        Input("hs-gaeld", "value"),
        Input("hs-region", "value"),
        Input(kategori_id, "value"),
        Input("hs-m2", "value"),
    )
    def opdater(indkomst, opsparing, gaeld, region, kategori, m2):
        indkomst, opsparing, gaeld = indkomst or 0, opsparing or 0, gaeld or 0
        maks = maks_koebspris(indkomst, opsparing, gaeld)
        laan = max(0, maks - opsparing)
        resultat = [
            html.Div(["Your maximum purchase price",
                      info(f"Assumption: total debt at most {GAELDSFAKTOR} x gross yearly income, and at least "
                           f"{MIN_EGENBETALING:.0%} of the price paid from savings. Both are starting points, and banks "
                           "decide case by case. Source: Finanstilsynet, guidance to the executive order on good practice "
                           "for property loans (VEJ no. 9458 of 1 June 2023): a down payment of 5% of the price is seen as "
                           "suitable, and a debt factor above 4 is treated as high.")],
                     style={"fontSize": TEKST, "color": MUTED}),
            html.Div(kr(maks), style={"fontSize": STOR, "fontWeight": "bold"}),
            html.Div(f"Loan: {kr(laan)}  |  Down payment: {kr(min(opsparing, maks))}",
                     style={"fontSize": TEKST, "color": MUTED}),
            html.Div(begraensning(indkomst, opsparing, gaeld),
                     style={"fontSize": TEKST, "color": INK, "marginTop": "6px"}),
        ]
        fig, inden, med_data, mangler = lav_kort(region, kategori, m2, maks)
        # The answer is the map's title (5-second rule); the choices are a short subtitle
        status = [
            html.Div(f"{inden} of {med_data} municipalities with sales are within budget",
                     style={"fontSize": STOR, "fontWeight": "bold"}),
            html.Div(f"{BOLIGTYPER.get(kategori, kategori)}, {m2} m², latest 4 quarters"
                     + (f". {mangler} with no sales (white)" if mangler else ""),
                     style={"fontSize": LILLE, "color": MUTED}),
        ]
        return resultat, status, fig

    @app.callback(
        Output("hs-m2", "value"),
        Output("hs-m2-tal", "value"),
        Input("hs-m2", "value"),
        Input("hs-m2-tal", "value"),
    )
    def synk_m2(slider, tal):
        if ctx.triggered_id == "hs-m2-tal":
            if tal is None:
                return no_update, no_update
            v = max(40, min(200, round(tal)))
            return v, v
        return no_update, slider

    return opdater


if __name__ == "__main__":
    app = Dash(__name__)
    app.layout = html.Div(style={"padding": "16px"}, children=[layout()])
    register_callbacks(app)
    app.run(debug=True, port=8004)
