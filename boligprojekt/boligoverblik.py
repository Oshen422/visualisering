"""Regional housing market overview from 2022 onwards.

Put these files in the same folder:
- parcel_rækkehus.csv
- Lejlighed(1).csv
- udbud010.csv (export from Finans Danmark, UDB010; see the instructions)

Run on its own: python boligoverblik.py   and open 127.0.0.1:8005
Use in the combined app (see samlet.py):
                import boligoverblik
                app.layout = html.Div([boligoverblik.layout(), ...])
                boligoverblik.register_callbacks(app)
"""

import os
import csv
import re
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, State, ctx

from stil import FIG_FONT, FIG_TITEL, INK, LILLE, MUTED, PANEL, SOFT, STOR, TEKST, info

MAPPE = os.path.dirname(os.path.abspath(__file__))


# ---------- Data: sales prices ----------
def hent_priser(filnavn, boligtype):
    d = pd.read_csv(
        os.path.join(MAPPE, filnavn),
        sep=";", encoding="cp1252", skiprows=[0, 1, 2, 4, 5],
    )
    d = d.rename(columns={d.columns[2]: "region"})
    d = d[d["region"].str.startswith("Region ", na=False)].copy()
    kvartaler = [c for c in d.columns if c[:4].isdigit() and int(c[:4]) >= 2022]
    d = d.melt(id_vars="region", value_vars=kvartaler,
               var_name="kvartal", value_name="pris")
    d["kvartal"] = d["kvartal"].str.replace("K", "Q")  # 2022K1 is shown as 2022Q1
    d["pris"] = pd.to_numeric(d["pris"], errors="coerce")
    d = d.dropna(subset=["pris"])
    d["boligtype"] = boligtype
    return d


priser = pd.concat([
    hent_priser("parcel_rækkehus.csv", "Parcel-/rækkehus"),
    hent_priser("Lejlighed(1).csv", "Ejerlejlighed"),
], ignore_index=True)
regioner = sorted(priser["region"].unique())

# ---------- Deflating: prices in constant prices of the latest quarter ----------
# Consumer price index from Statistics Denmark, table PRIS01 (2025 = 100),
# quarterly average of the monthly index. Money over time is shown in constant prices.
cpi = pd.read_csv(os.path.join(MAPPE, "cpi_kvartal.csv")).set_index("kvartal")["cpi"]
REF_KVARTAL = priser["kvartal"].max()
priser["pris_fast"] = priser["pris"] * cpi[REF_KVARTAL] / priser["kvartal"].map(cpi)
if priser["pris_fast"].isna().any():
    raise ValueError("cpi_kvartal.csv is missing quarters that are in the price data.")


# ---------- Data: number of homes for sale ----------
def hent_udbud(filnavn):
    """Read the wide CSV export from the Finans Danmark table UDB010.

    The CSV must have months as columns and regions as rows.
    Select only 'Udbudte boliger' (homes for sale) and both houses and flats.
    """
    sti = os.path.join(MAPPE, filnavn)
    if not os.path.exists(sti):
        return pd.DataFrame(columns=["region", "boligtype", "måned", "antal"])

    # The export can come with slightly different character encodings.
    try:
        with open(sti, encoding="utf-8-sig", newline="") as fil:
            rækker = list(csv.reader(fil, delimiter=";"))
    except UnicodeDecodeError:
        with open(sti, encoding="cp1252", newline="") as fil:
            rækker = list(csv.reader(fil, delimiter=";"))

    # Find the row with the month column headings.
    mønster = re.compile(r"^20\d{2}M\d{2}$", re.IGNORECASE)
    overskrift = next((i for i, række in enumerate(rækker)
                       if sum(bool(mønster.fullmatch(c.strip())) for c in række) >= 2), None)
    if overskrift is None:
        raise ValueError("Cannot find months as columns in udbud010.csv. "
                         "Export from UDB010 with months across the table.")

    kolonner = [(i, tekst.strip().upper()) for i, tekst in enumerate(rækker[overskrift])
                if mønster.fullmatch(tekst.strip()) and int(tekst[:4]) >= 2022]

    boligtype = None
    udbudte = None
    data = []
    for række in rækker[overskrift + 1:]:
        # The keywords below match the Danish labels in the Finans Danmark export.
        for felt in række[:kolonner[0][0]]:
            felt = felt.strip().lower()
            if "ejerlejlig" in felt:
                boligtype = "Ejerlejlighed"
            elif "parcel" in felt and "rækkehus" in felt:
                boligtype = "Parcel-/rækkehus"
            if "nedtagne boliger" in felt:
                udbudte = False
            elif "udbudte boliger" in felt:
                udbudte = True

        region = next((felt.strip() for felt in række[:kolonner[0][0]]
                       if felt.strip().startswith("Region ")), None)
        if region is None or boligtype is None or udbudte is False:
            continue
        for indeks, måned in kolonner:
            if indeks >= len(række):
                continue
            tekst = række[indeks].strip().replace(".", "").replace(",", ".")
            try:
                antal = int(float(tekst))
            except ValueError:
                continue
            data.append([region, boligtype, måned, antal])

    d = pd.DataFrame(data, columns=["region", "boligtype", "måned", "antal"])
    if d.empty:
        raise ValueError("No supply figures found. Check that the CSV file is from UDB010 "
                         "with regions, both property types and 'Udbudte boliger'.")
    if d.duplicated(["region", "boligtype", "måned"]).any():
        raise ValueError("Duplicate figures in the UDB010 export. Select only 'Udbudte boliger'.")
    return d


udbud = hent_udbud("udbud010.csv")

# Keep only the last month of each quarter: March, June, September and December.
# The supply figure is the number of homes for sale at the end of the quarter (not the sum of 3 months).
udbud = udbud[udbud["måned"].str[-2:].isin(["03", "06", "09", "12"])].copy()
udbud["kvartal"] = (udbud["måned"].str[:4] + "Q" +
                    ((udbud["måned"].str[-2:].astype(int) - 1) // 3 + 1).astype(str))

# Use the same last quarter as the price data, so both graphs cover the same period.
udbud = udbud[udbud["kvartal"] <= priser["kvartal"].max()]


# ---------- Layout ----------

# Display names for the property types (the values in the data stay in Danish).
BOLIGTYPER = {"Ejerlejlighed": "Flats", "Parcel-/rækkehus": "Houses"}  # short labels; full names in the (i) text

kort_style = {
    "flex": "1", "minWidth": "200px", "padding": "16px", "boxSizing": "border-box",
    "border": "1px solid #dddddd", "borderRadius": "10px",
    "backgroundColor": "white", "cursor": "pointer",
}
KORT_P = {"margin": "4px 0"}  # text lines inside the cards

def layout():
    return html.Div(style={
        "fontFamily": "sans-serif", "fontSize": TEKST, "color": INK, "padding": "20px", "flex": "1",
        "backgroundColor": PANEL, "borderRadius": "10px",
    }, children=[
        html.H2("Housing market overview", style={"marginTop": "0", "fontSize": STOR}),
        html.P("The housing market in the Danish regions since 2022"),

        html.Div(style={"display": "flex", "gap": "20px", "flexWrap": "wrap"}, children=[
            html.Div(style={"flex": "1", "minWidth": "240px"}, children=[
                html.Label("Region (the map follows your choice)"),
                dcc.Dropdown(id="bo-region", options=regioner,
                             value="Region Hovedstaden", clearable=False, searchable=False),
            ]),
            html.Div(style={"flex": "1", "minWidth": "240px"}, children=[
                html.Label(["Property type (used in both panels)",
                            info("Flats: owner-occupied flats (ejerlejligheder). Houses: detached and terraced "
                                 "houses (parcel- og rækkehuse). Same groups as in Finans Danmark's statistics.")]),
                # Two buttons instead of a dropdown: both choices are visible, and one click switches
                dcc.RadioItems(id="bo-boligtype", className="knapvalg", inline=True,
                               options=[{"label": navn, "value": kode} for kode, navn in BOLIGTYPER.items()],
                               value="Ejerlejlighed"),
            ]),
        ]),

        html.Div(style={"display": "flex", "gap": "20px", "flexWrap": "wrap",
                        "marginTop": "25px"}, children=[
            html.Div(id="bo-udbud-kort", n_clicks=0, style=kort_style, children=[
                html.H3("Homes for sale", style={"fontSize": TEKST, "margin": "0 0 4px"}),
                html.H2(id="bo-udbud-tal", style={"fontSize": STOR, "margin": "0 0 8px"}),
                html.P(id="bo-udbud-periode", style=KORT_P),
                html.P(id="bo-udbud-aendring", style=KORT_P),
                html.P(id="bo-udbud-hint", style={**KORT_P, "color": "#2a78d6", "marginTop": "10px"}),
            ]),
            html.Div(id="bo-pris-kort", n_clicks=0, style=kort_style, children=[
                html.H3("Sales price per m²", style={"fontSize": TEKST, "margin": "0 0 4px"}),
                html.H2(id="bo-pris-tal", style={"fontSize": STOR, "margin": "0 0 8px"}),
                html.P(id="bo-pris-periode", style=KORT_P),
                html.P(id="bo-pris-aendring", style=KORT_P),
                html.P(id="bo-pris-hint", style={**KORT_P, "color": "#2a78d6", "marginTop": "10px"}),
            ]),
        ]),

        dcc.Store(id="bo-valgt-graf", data="pris"),  # overview first: the price trend is open from the start
        html.Div(id="bo-graf-område", style={"display": "block", "marginTop": "20px"}, children=[
            dcc.Graph(id="bo-linje", config={"displayModeBar": False, "scrollZoom": False, "doubleClick": False}),
            html.P(id="bo-graf-tekst", style={"fontSize": LILLE, "color": MUTED, "margin": "4px 0 0"}),
        ]),
        html.P("Source: Finans Danmark (UDB010, BM010), Statistics Denmark (PRIS01)",
               style={"fontSize": LILLE, "color": SOFT, "marginTop": "25px"}),
    ])


# ---------- Callbacks ----------
def register_callbacks(app):
    @app.callback(
        Output("bo-valgt-graf", "data"),
        Input("bo-udbud-kort", "n_clicks"),
        Input("bo-pris-kort", "n_clicks"),
        State("bo-valgt-graf", "data"),
        prevent_initial_call=True,
    )
    def vælg_graf(udbud_klik, pris_klik, valgt):
        ny = "udbud" if ctx.triggered_id == "bo-udbud-kort" else "pris"
        return ny  # The graph is always visible (hiding it would make the left panel shorter than the right).


    @app.callback(
        Output("bo-udbud-tal", "children"),
        Output("bo-udbud-periode", "children"),
        Output("bo-udbud-aendring", "children"),
        Output("bo-pris-tal", "children"),
        Output("bo-pris-periode", "children"),
        Output("bo-pris-aendring", "children"),
        Output("bo-linje", "figure"),
        Output("bo-graf-område", "style"),
        Output("bo-udbud-kort", "style"),
        Output("bo-pris-kort", "style"),
        Output("bo-graf-tekst", "children"),
        Output("bo-udbud-hint", "children"),
        Output("bo-pris-hint", "children"),
        Input("bo-region", "value"),
        Input("bo-boligtype", "value"),
        Input("bo-valgt-graf", "data"),
    )
    def opdater(region, boligtype, valgt):
        p = priser[(priser["region"] == region) & (priser["boligtype"] == boligtype)].sort_values("kvartal")
        første_p, seneste_p = p.iloc[0], p.iloc[-1]
        pris_tal = f"DKK {seneste_p['pris_fast']:,.0f}"
        pris_periode = f"Latest quarter: {seneste_p['kvartal']} (constant {REF_KVARTAL} prices)"
        pris_ændring = (f"Real change since {første_p['kvartal']}: "
                       f"{(seneste_p['pris_fast'] / første_p['pris_fast'] - 1) * 100:+.1f}%")

        u = udbud[(udbud["region"] == region) & (udbud["boligtype"] == boligtype)].sort_values("kvartal")
        if u.empty:
            udbud_tal, udbud_periode, udbud_ændring = "—", "Awaiting udbud010.csv", ""
        else:
            første_u, seneste_u = u.iloc[0], u.iloc[-1]
            udbud_tal = f"{seneste_u['antal']:,}"
            udbud_periode = f"Latest quarter (end of quarter): {seneste_u['kvartal']}"
            if første_u["antal"] > 0:
                procent = (seneste_u["antal"] / første_u["antal"] - 1) * 100
                udbud_ændring = f"Change since {første_u['kvartal']}: {procent:+.1f}%"
            else:
                udbud_ændring = ""

        graf_style = {"display": "block", "marginTop": "20px"} if valgt else {"display": "none"}
        if valgt == "udbud" and not u.empty:
            fig = px.line(u, x="kvartal", custom_data=["kvartal"], y="antal", markers=True,
                          title=f"<b>Homes for sale</b><br><span style='font-size:{LILLE};color:{MUTED}'>Number at the end of each quarter</span>",
                          labels={"kvartal": "Quarter", "antal": "Number of homes"})
            sidste_x, sidste_y, maerkat = u["kvartal"].iloc[-1], u["antal"].iloc[-1], f"{u['antal'].iloc[-1]:,}"
            hover = "%{customdata[0]}<br>%{y:,} homes for sale<extra></extra>"
        else:
            fig = px.line(p, x="kvartal", custom_data=["kvartal"], y="pris_fast", markers=True,
                          title=f"<b>Sales price per m²</b><br><span style='font-size:{LILLE};color:{MUTED}'>DKK, constant {REF_KVARTAL} prices</span>",
                          labels={"kvartal": "Quarter", "pris_fast": "DKK per m²"})
            sidste_x, sidste_y, maerkat = p["kvartal"].iloc[-1], p["pris_fast"].iloc[-1], f"{p['pris_fast'].iloc[-1]:,.0f}"
            hover = "%{customdata[0]}<br>DKK %{y:,.0f} per m²<extra></extra>"
            if valgt == "udbud":
                graf_style = {"display": "none"}  # No supply data yet.
        fig.update_traces(line_color="#2a78d6", hovertemplate=hover)  # e.g. "2024Q1 / DKK 44,691 per m²" (customdata: the x-axis only shows years)
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white", dragmode=False,
                          font=FIG_FONT, title_font=FIG_TITEL)
        # No zooming or panning. Muted grid (Tufte): light grey horizontal lines only.
        # Year labels at the first quarter of each year, horizontal. Hover still shows the quarter.
        kvartaler_i_graf = list(dict.fromkeys(fig.data[0].x))
        aar_ticks = [k for k in kvartaler_i_graf if k.endswith("Q1")]
        fig.update_xaxes(fixedrange=True, showgrid=False, linecolor="#999999",
                         tickmode="array", tickvals=aar_ticks, ticktext=[k[:4] for k in aar_ticks],
                         tickangle=0, title_text="Year (one point per quarter)")
        fig.update_yaxes(fixedrange=True, gridcolor="#E6E6E6", zeroline=False, tickformat=",")
        # Direct label right of the latest point, so the end value can be read without the y-axis
        fig.add_annotation(x=sidste_x, y=sidste_y, text=f"<b>{maerkat}</b>", showarrow=False,
                           xanchor="left", yanchor="middle", xshift=8)
        # Title flush with the panel's left edge and close to the top; room for the label on the right
        fig.update_layout(margin={"t": 60, "l": 0, "r": 70},
                          title={"x": 0, "xref": "container", "xanchor": "left", "y": 0.97, "yanchor": "top"})
        fig.update_yaxes(automargin=True)

        typ = BOLIGTYPER[boligtype].lower()
        if valgt == "udbud" and not u.empty:
            graf_tekst = [f"{BOLIGTYPER[boligtype]}, {region}.",
                          info("Homes listed for sale at the end of each quarter (monthly figures, "
                               "last month of each quarter). Source: Finans Danmark, table UDB010.")]
        else:
            graf_tekst = [f"{BOLIGTYPER[boligtype]}, {region}. Adjusted for inflation.",
                          info("Realised sales price: what homes actually sold for, not the asking price. "
                               f"Adjusted for inflation with the consumer price index (2025 = 100), quarterly "
                               f"averages of the monthly index, shown in {REF_KVARTAL} prices. Sources: Finans Danmark, "
                               "table BM010 (prices), and Statistics Denmark, table PRIS01 (consumer price index).")]

        udbud_style = {**kort_style, "border": "2px solid #2a78d6" if valgt == "udbud" else "1px solid #dddddd"}
        pris_style = {**kort_style, "border": "2px solid #2a78d6" if valgt == "pris" else "1px solid #dddddd"}
        # The hint under each card says what a click will do.
        udbud_aaben = valgt == "udbud" and not u.empty
        udbud_hint = "Shown in the chart" if udbud_aaben else "Show the trend"
        pris_hint = "Shown in the chart" if valgt == "pris" else "Show the trend"
        return (udbud_tal, udbud_periode, udbud_ændring,
                pris_tal, pris_periode, pris_ændring,
                fig, graf_style, udbud_style, pris_style, graf_tekst,
                udbud_hint, pris_hint)


if __name__ == "__main__":
    app = Dash(__name__)
    app.layout = layout()
    register_callbacks(app)
    app.run(debug=True, port=8005)
