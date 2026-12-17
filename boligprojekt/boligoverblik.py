"""Regionalt boligmarkedsoverblik fra 2022 og frem.

Læg disse filer i samme mappe:
- parcel_rækkehus.csv
- Lejlighed(1).csv
- udbud010.csv (eksport fra Finans Danmark, UDB010; se vejledningen)

Kør alene:      python boligoverblik.py   og åbn 127.0.0.1:8005
Brug i samlet app (se samlet.py):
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

MAPPE = os.path.dirname(os.path.abspath(__file__))


# ---------- Data: salgspriser ----------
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
    d["pris"] = pd.to_numeric(d["pris"], errors="coerce")
    d = d.dropna(subset=["pris"])
    d["boligtype"] = boligtype
    return d


priser = pd.concat([
    hent_priser("parcel_rækkehus.csv", "Parcel-/rækkehus"),
    hent_priser("Lejlighed(1).csv", "Ejerlejlighed"),
], ignore_index=True)
regioner = sorted(priser["region"].unique())


# ---------- Data: antal boliger til salg ----------
def hent_udbud(filnavn):
    """Læs den brede CSV-eksport fra Finans Danmarks tabel UDB010.

    CSV'en skal have måneder som kolonner og regionerne som rækker.
    Vælg kun 'Udbudte boliger' og både huse og ejerlejligheder.
    """
    sti = os.path.join(MAPPE, filnavn)
    if not os.path.exists(sti):
        return pd.DataFrame(columns=["region", "boligtype", "måned", "antal"])

    # Statistikbanken kan eksportere med lidt forskellig tegnkodning.
    try:
        with open(sti, encoding="utf-8-sig", newline="") as fil:
            rækker = list(csv.reader(fil, delimiter=";"))
    except UnicodeDecodeError:
        with open(sti, encoding="cp1252", newline="") as fil:
            rækker = list(csv.reader(fil, delimiter=";"))

    # Find rækken med månedernes kolonneoverskrifter.
    mønster = re.compile(r"^20\d{2}M\d{2}$", re.IGNORECASE)
    overskrift = next((i for i, række in enumerate(rækker)
                       if sum(bool(mønster.fullmatch(c.strip())) for c in række) >= 2), None)
    if overskrift is None:
        raise ValueError("Kan ikke finde måneder som kolonner i udbud010.csv. "
                         "Eksportér fra UDB010 med måned på tværs af tabellen.")

    kolonner = [(i, tekst.strip().upper()) for i, tekst in enumerate(rækker[overskrift])
                if mønster.fullmatch(tekst.strip()) and int(tekst[:4]) >= 2022]

    boligtype = None
    udbudte = None
    data = []
    for række in rækker[overskrift + 1:]:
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
        raise ValueError("Ingen udbudstal fundet. Kontrollér at CSV-filen er fra UDB010 "
                         "med regioner, begge boligtyper og 'Udbudte boliger'.")
    if d.duplicated(["region", "boligtype", "måned"]).any():
        raise ValueError("Dublerede tal i UDB010-eksporten. Vælg kun 'Udbudte boliger'.")
    return d


udbud = hent_udbud("udbud010.csv")

# Behold kun sidste måned i hvert kvartal: marts, juni, september og december.
# Udbudstallet er antal boliger til salg ved kvartalets udgang (ikke summen af 3 måneder).
udbud = udbud[udbud["måned"].str[-2:].isin(["03", "06", "09", "12"])].copy()
udbud["kvartal"] = (udbud["måned"].str[:4] + "K" +
                    ((udbud["måned"].str[-2:].astype(int) - 1) // 3 + 1).astype(str))

# Brug samme sidste kvartal som prisdataene, så begge grafer dækker samme periode.
udbud = udbud[udbud["kvartal"] <= priser["kvartal"].max()]


# ---------- Layout ----------

kort_style = {
    "flex": "1", "minWidth": "270px", "padding": "20px",
    "border": "1px solid #dddddd", "borderRadius": "10px",
    "backgroundColor": "white", "cursor": "pointer",
}

def layout():
    return html.Div(style={
        "fontFamily": "sans-serif", "padding": "20px",
        "backgroundColor": "#fafafa", "borderRadius": "10px",
    }, children=[
        html.H2("Boligmarkedsoverblik", style={"marginTop": "0"}),
        html.P("Boligmarkedet i de danske regioner siden 2022"),

        html.Div(style={"display": "flex", "gap": "20px", "flexWrap": "wrap"}, children=[
            html.Div(style={"flex": "1", "minWidth": "240px"}, children=[
                html.Label("Region"),
                dcc.Dropdown(id="bo-region", options=regioner,
                             value="Region Hovedstaden", clearable=False),
            ]),
            html.Div(style={"flex": "1", "minWidth": "240px"}, children=[
                html.Label("Boligtype"),
                dcc.Dropdown(id="bo-boligtype",
                             options=["Ejerlejlighed", "Parcel-/rækkehus"],
                             value="Ejerlejlighed", clearable=False),
            ]),
        ]),

        html.Div(style={"display": "flex", "gap": "20px", "flexWrap": "wrap",
                        "marginTop": "25px"}, children=[
            html.Div(id="bo-udbud-kort", n_clicks=0, style=kort_style, children=[
                html.H3("Boliger til salg"),
                html.H2(id="bo-udbud-tal"),
                html.P(id="bo-udbud-periode"),
                html.P(id="bo-udbud-aendring"),
                html.P("Klik her for at se udviklingen", style={"color": "#2a78d6"}),
            ]),
            html.Div(id="bo-pris-kort", n_clicks=0, style=kort_style, children=[
                html.H3("Salgspris pr. m²"),
                html.H2(id="bo-pris-tal"),
                html.P(id="bo-pris-periode"),
                html.P(id="bo-pris-aendring"),
                html.P("Klik her for at se udviklingen", style={"color": "#2a78d6"}),
            ]),
        ]),

        dcc.Store(id="bo-valgt-graf", data=None),
        html.Div(id="bo-graf-område", style={"display": "none"}, children=[
            dcc.Graph(id="bo-linje"),
        ]),
        html.P("Kilder: Finans Danmark, UDB010 (udbud) og BM010 (handelspriser)",
               style={"fontSize": "12px", "color": "#666666", "marginTop": "25px"}),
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
        return None if ny == valgt else ny  # Andet klik skjuler grafen.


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
        Input("bo-region", "value"),
        Input("bo-boligtype", "value"),
        Input("bo-valgt-graf", "data"),
    )
    def opdater(region, boligtype, valgt):
        p = priser[(priser["region"] == region) & (priser["boligtype"] == boligtype)].sort_values("kvartal")
        første_p, seneste_p = p.iloc[0], p.iloc[-1]
        pris_tal = f"{seneste_p['pris']:,.0f} kr.".replace(",", ".")
        pris_periode = f"Seneste kvartal: {seneste_p['kvartal']}"
        pris_ændring = (f"Ændring siden {første_p['kvartal']}: "
                       f"{(seneste_p['pris'] / første_p['pris'] - 1) * 100:+.1f} %").replace(".", ",")

        u = udbud[(udbud["region"] == region) & (udbud["boligtype"] == boligtype)].sort_values("kvartal")
        if u.empty:
            udbud_tal, udbud_periode, udbud_ændring = "—", "Afventer udbud010.csv", ""
        else:
            første_u, seneste_u = u.iloc[0], u.iloc[-1]
            udbud_tal = f"{seneste_u['antal']:,}".replace(",", ".")
            udbud_periode = f"Seneste kvartal (ultimo): {seneste_u['kvartal']}"
            if første_u["antal"] > 0:
                procent = (seneste_u["antal"] / første_u["antal"] - 1) * 100
                udbud_ændring = f"Ændring siden {første_u['kvartal']}: {procent:+.1f} %".replace(".", ",")
            else:
                udbud_ændring = ""

        graf_style = {"display": "block", "marginTop": "20px"} if valgt else {"display": "none"}
        if valgt == "udbud" and not u.empty:
            fig = px.line(u, x="kvartal", y="antal", markers=True,
                          title=f"Boliger til salg ved kvartalets udgang: {region} – {boligtype}",
                          labels={"kvartal": "Kvartal", "antal": "Antal boliger"})
        else:
            fig = px.line(p, x="kvartal", y="pris", markers=True,
                          title=f"Prisudvikling: {region} – {boligtype}",
                          labels={"kvartal": "Kvartal", "pris": "Salgspris pr. m² (kr.)"})
            if valgt == "udbud":
                graf_style = {"display": "none"}  # Ingen udbudsdata endnu.
        fig.update_traces(line_color="#2a78d6")
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")

        udbud_style = {**kort_style, "border": "2px solid #2a78d6" if valgt == "udbud" else "1px solid #dddddd"}
        pris_style = {**kort_style, "border": "2px solid #2a78d6" if valgt == "pris" else "1px solid #dddddd"}
        return (udbud_tal, udbud_periode, udbud_ændring,
                pris_tal, pris_periode, pris_ændring,
                fig, graf_style, udbud_style, pris_style)


if __name__ == "__main__":
    app = Dash(__name__)
    app.layout = layout()
    register_callbacks(app)
    app.run(debug=True, port=8005)
