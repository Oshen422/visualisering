# Housing dashboard for first-time buyers in Denmark

An interactive Dash and Plotly dashboard with two panels:

- **Left:** homes for sale and the realised price per m² by region, from 2022 onwards. Prices are shown in constant 2026Q2 prices (adjusted for inflation).
- **Right:** a loan calculator and a map of what a home of the chosen size would cost in each municipality.

## Run it

```
pip install -r requirements.txt
python samlet.py
```

Then open http://127.0.0.1:8050 in a browser.

The two panels can also be run on their own: `python boligoverblik.py` (left panel, port 8005) and `python dashboard.py` (right panel).

## Files that must be in the same folder as `samlet.py`

| File | Used for | Where it comes from |
|---|---|---|
| `samlet.py` | Combined app (start this one) | In the repo |
| `boligoverblik.py` | Left panel | In the repo |
| `dashboard.py` | Right panel | In the repo |
| `stil.py` | Text sizes and colours used by both panels | In the repo |
| `assets/stil.css` | Page background, slider colour and the (i) info boxes (loaded by Dash automatically) | In the repo |
| `arkiv/` | Old prototype, early notebooks and old report notes. Not used by the dashboard (see `arkiv/README.md`) | In the repo |
| `Lejlighed(1).csv` | Prices per m², owner-occupied flats, by region | Manual export from Finans Danmark (see below) |
| `parcel_rækkehus.csv` | Prices per m², detached and terraced houses, by region | Manual export from Finans Danmark (see below) |
| `udbud010.csv` | Homes for sale per month, by region | Manual export from Finans Danmark, table UDB010 (see below) |
| `priser_kommuner.csv` | Prices per m² by municipality (map) | `python fetch_finansdk.py` (table BM010) |
| `kommuner.geojson` | Municipality boundaries (map) | Simplified from DAGI, https://github.com/ok-dk/dagi |
| `cpi_kvartal.csv` | Consumer price index per quarter (2025 = 100), used to adjust prices for inflation | Statistics Denmark, table PRIS01, monthly values averaged per quarter |

All of these files are already in the repo, so you only need the steps below if you want to update the data.

## Updating the data

### `priser_kommuner.csv` (automatic)

```
python fetch_finansdk.py
```

This downloads table BM010 from Finans Danmark (rkr.statistikbank.dk) and writes `priser_kommuner.csv`. It also downloads BM011 (postcodes) to `priser_postnumre.csv`, which the dashboard does not use yet.

### `Lejlighed(1).csv` and `parcel_rækkehus.csv` (manual export)

1. Go to the Finans Danmark housing market statistics at https://rkr.statistikbank.dk and open the table with realised prices per m² (BM010).
2. Select the property category (one file for `Ejerlejlighed`, one for `Parcel-/rækkehus`), the area `Hele landet` and the regions, and all quarters from 2022K1.
3. Show the quarters across the table and regions as rows, and download as CSV (semicolon separated).
4. Save the files as `Lejlighed(1).csv` and `parcel_rækkehus.csv`.

### `udbud010.csv` (manual export)

1. Open table UDB010 (homes on the market) in the same statistics bank.
2. Select `Udbudte boliger` only (not `Nedtagne boliger`), both property categories (`Ejerlejlighed` and `Parcel-/rækkehuse`), and all regions.
3. Show the months across the table and the regions as rows, and download as CSV.
4. Save the file as `udbud010.csv`.

The code looks for months written as `2022M01` in the column headings. If the export has a different layout, the dashboard stops with an error message that says what is wrong.

### `cpi_kvartal.csv`

Take the monthly consumer price index (PRIS01, 2025 = 100) from Statistics Denmark. Each quarter is the mean of its three months. The dashboard converts prices to the latest quarter's prices (2026Q2) by multiplying each price by the index of the latest quarter divided by the index of the price's own quarter.

## Notes

- The interface is in English. Region, municipality and source names are the original Danish names.
- The map shows nominal prices, the average over the latest four quarters. The line chart on the left is adjusted for inflation.
- Variable and function names in the code are still Danish.
