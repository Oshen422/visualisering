# Rettelser til Overleaf (20. december 2026)

> **Afløst 20. december kl. 18:30.** Overleaf viste sig at være den ældste version (samme som `arkiv/paper.tex.orig`), så mange af sætningerne herunder findes ikke i Overleaf. Kopiér i stedet hele `paper.tex` og `references.bib` fra repoet ind i Overleaf. Forfatterlinjen fra Overleaf (Oscar Hannibal Henum) er allerede sat ind i repoets `paper.tex`. Listen herunder kan bruges til at se, hvad der er ændret.

Alle rettelser er allerede lavet i `paper.tex` og `references.bib` i repoet (`boligprojekt/visualisering_rapport/`). Overleaf-versionen kan være lidt anderledes end repo-kopien, så søg på teksten under **Find**. Hvis den ikke findes præcist, så find det tilsvarende sted.

Den nemmeste vej: kopiér hele `paper.tex` og `references.bib` fra repoet ind i Overleaf, hvis ingen har ændret i Overleaf siden 19. december.

## 1. Figure 1, billedtekst

**Find:**
```latex
\caption{Overview of the dashboard. The left panel gives a regional overview of the housing market: \textbf{(a)} selection of region and property type, \textbf{(b)} number of homes for sale at the end of the latest quarter, \textbf{(c)} realised sales price per m\textsuperscript{2}, and \textbf{(d)} the development over time, shown when a key figure card is clicked. The right panel connects the market to the user's own finances: \textbf{(e)} a loan calculator estimating the maximum purchase price, \textbf{(f)} selection of region, property type and home size, and \textbf{(g)} a municipality map where colour encodes the price of a home of the chosen size and an orange outline marks the municipalities within the user's budget. The interface is in Danish.}
```

**Erstat med:**
```latex
\caption{Overview of the dashboard. The left panel gives a regional overview of the housing market: \textbf{(a)} selection of region and property type, which also apply to the right panel, \textbf{(b)} number of homes for sale at the end of the latest quarter, \textbf{(c)} realised sales price per m\textsuperscript{2} in constant 2026Q2 prices, and \textbf{(d)} the development over time of the selected key figure, with the latest value labelled directly. The right panel connects the market to the user's own finances: \textbf{(e)} a loan calculator estimating the maximum purchase price, \textbf{(f)} selection of area and home size, and \textbf{(g)} a municipality map whose title states how many municipalities are within the user's budget. Within budget, colour encodes the price of a home of the chosen size; municipalities over budget are grey, and municipalities without sales are white with a dark outline. Short explanations and sources are available behind the (i) icons.}
```

## 2. Abstract

**Find:**
```latex
the number of homes for sale and the realised sales price per square metre, including their development since 2022.
```

**Erstat med:**
```latex
the number of homes for sale and the realised sales price per square metre, including their development since 2022, with prices adjusted for inflation.
```

## 3. Introduction

**Find:**
```latex
Asking prices can furthermore be misleading, as they are typically well above the price a home is eventually sold for.
```

**Erstat med:**
```latex
Asking prices can furthermore be misleading, as they are typically higher than the price a home is eventually sold for.
```

## 4. Data sources, liste

**Find:**
```latex
for owner-occupied flats and detached/terraced houses, from 2022Q1 to 2026Q2.
```

**Erstat med:**
```latex
for owner-occupied flats and detached/terraced houses, from 2022Q1 to 2026Q2, shown in constant 2026Q2 prices.
```

## 5. Data sources, nyt afsnit efter listen (indsættes før "We considered limiting")

**Find:**
```latex
We considered limiting the data to Copenhagen and North Zealand,
```

**Erstat med:**
```latex
The regional prices are adjusted for inflation with the consumer price index from Statistics Denmark (PRIS01, 2025 = 100)~\cite{dst2026pris01}. We average the monthly index per quarter and express all regional prices in constant 2026Q2 prices, so the line chart and the change since 2022Q1 show the real development. The municipal prices on the map are kept nominal: the map is a snapshot of the latest four quarters without a time dimension, and deflating would scale all municipalities by almost the same factor.

We considered limiting the data to Copenhagen and North Zealand,
```

## 6. Loan calculator

**Find:**
```latex
and a down payment of at least 5\,\%~\cite{nordea2026}.
```

**Erstat med:**
```latex
and a down payment of at least 5\,\%~\cite{nordea2026}. The 5\,\% is not stated in the executive order on good practice for property loans itself; it comes from the Danish FSA's guidance to the order, which by default treats a down payment of 5\,\% of the price as suitable~\cite{finanstilsynet2023vejledning}.
```

## 7. Visual Design, venstre panel

**Find:**
```latex
After selecting a region and property type (a), the user sees two key figure cards: the number of homes for sale at the end of the latest quarter (b) and the realised sales price per m\textsuperscript{2} (c) (T1). Each card combines a number, the period it refers to and a short sentence with the percentage change since 2022Q1, so the figures can be understood without prior knowledge. Clicking a card shows a line chart of its development per quarter (d) (T2); clicking it again hides the chart, and the active card is marked with a blue border. Comparison between regions is done by switching region in the dropdown.
```

**Erstat med:**
```latex
After selecting a region and property type (a), the user sees two key figure cards: the number of homes for sale at the end of the latest quarter (b) and the realised sales price per m\textsuperscript{2} in constant 2026Q2 prices (c) (T1). Each card combines a number, the period it refers to and a short sentence with the percentage change since 2022Q1, for prices the real change after adjusting for inflation, so the figures can be understood without prior knowledge. Below the cards, a line chart shows the development per quarter of the selected key figure (d) (T2). The chart is always visible; clicking the other card switches the chart, and the selected card is marked with a blue border. The latest value is labelled at the end of the line, so it can be read without the y-axis. Comparison between regions is done by switching region in the dropdown. The region and property type chosen here also apply to the right panel.
```

## 8. Visual Design, højre panel

**Find:**
```latex
Below, the user selects a region (or the whole country), a property type and a home size (f). The map (g) shows the municipalities of the chosen region, with the map zoomed to fit them. Colour encodes the price of a home of the chosen size using a sequential single-hue blue scale~\cite{harrower2003colorbrewer}, where darker means more expensive. The colour scale is fixed for the whole country, so colours are comparable when switching between regions. Municipalities within the user's budget are marked with an orange outline, and a sentence above the map states how many municipalities are within budget (T4). Municipalities without sales in the period are shown in grey.
```

**Erstat med:**
```latex
Below, the user selects a home size with a slider or a number field (f). The map follows the region chosen in the left panel, but can also be set to the whole country or to Copenhagen and its surroundings. The map (g) shows the municipalities of the chosen area, zoomed to fit them. Its title states the answer to T4 directly, for example ``55 of 77 municipalities with sales are within budget''. Municipalities within budget are coloured by the price of a home of the chosen size using a sequential single-hue blue scale~\cite{harrower2003colorbrewer}, where darker means more expensive. The colour scale is fixed for the whole country, so colours are comparable when switching between regions. Municipalities over budget are a flat grey, and municipalities without sales in the period are white with a dark outline.
```

## 9. Visual Design, nyt afsnit om tekst (indsættes før Accessibility)

**Find:**
```latex
\paragraph*{Accessibility.}
```

**Erstat med:**
```latex
\paragraph*{Text and explanations.}
Text is limited to four sizes, one of them used only for the page title, and all text is dark blue on white panels, placed on a light blue page background. Titles are short and captions are one line. Longer explanations of terms, calculation methods and sources are placed behind (i) icons, which open on hover or click, so text does not compete with the data.

\paragraph*{Accessibility.}
```

## 10. Accessibility

**Find:**
```latex
Budget status is encoded by an outline rather than by a second colour scale, so it remains visible to users with colour vision deficiencies and in greyscale print, and a sentence states the result in text. The sequential blue scale varies in lightness and is readable for colour-blind users.
```

**Erstat med:**
```latex
Budget status is encoded by hue: municipalities within budget are blue, and municipalities over budget are a flat grey without hue. In greyscale print, light blue and grey can be hard to tell apart, so the status is also given in text: the map title states how many municipalities are within budget, and hovering states the status of each municipality. The sequential blue scale varies in lightness and is readable for colour-blind users. Municipalities without sales have a dark outline, so they remain visible in greyscale. Body text and captions have a contrast ratio of at least 7:1 on white.
```

## 11. Terminology

**Find:**
```latex
The interface does not currently explain these terms in place; we suggest adding short explanations or tooltips to the dashboard, and describe this suggestion in \texttt{NATRAPPORT.md} rather than changing the dashboard code here.
```

**Erstat med:**
```latex
The dashboard explains both terms in short tooltips, shown when the user hovers over or clicks the (i) icon next to the chart and map captions.
```

## 12. Evaluation, Visibility of system status

**Find:**
```latex
and the key figure cards and loan result state the period and the resulting numbers directly.
```

**Erstat med:**
```latex
and the key figure cards, the loan result and the map title state the period and the resulting numbers directly.
```

## 13. Evaluation, Match with the real world

**Find:**
```latex
\textbf{Match with the real world.} The interface is in Danish and uses the same regions and property types as Finans Danmark's own statistics. Statistical terms such as ``realised sales price'' and ``homes for sale'' are not explained in the interface itself (see Terminology above).
```

**Erstat med:**
```latex
\textbf{Match with the real world.} The interface is in English, while region, municipality and source names are the Danish originals from Finans Danmark, and it uses the same regions and property types as Finans Danmark's own statistics. Statistical terms such as ``realised sales price'' and ``homes for sale'' are explained in short tooltips (see Terminology above).
```

## 14. Evaluation, User control and freedom

**Find:**
```latex
\textbf{User control and freedom.} Clicking a key figure card a second time hides its chart again, so the user is not stuck with an unwanted view. The two panels do not share a region or property type selection, however, so changing the view in one panel does not update the other.
```

**Erstat med:**
```latex
\textbf{User control and freedom.} The user switches between the two key figures by clicking the cards, and the chart below always shows the selected one. The region and property type chosen in the left panel also apply to the map, so the user does not have to repeat the selection, while the map's own area dropdown still allows a different view. The link is one-way, however: changing the area on the map does not update the market overview.
```

## 15. Evaluation, Consistency and standards

**Find:**
```latex
\textbf{Consistency and standards.} Both panels use the same dropdown and card style, and the map's colour scale
```

**Erstat med:**
```latex
\textbf{Consistency and standards.} Both panels use the same dropdown and card style, the same text sizes and the same colours, and the map's colour scale
```

## 16. Evaluation, Consistency and standards (regionsnavne)

**Find:**
```latex
while the right panel also offers ``Hele landet'' and a custom grouping, ``K{\o}benhavn og omegn'', that does not correspond to an official region name.
```

**Erstat med:**
```latex
while the right panel also offers ``Whole country'' and a custom grouping, ``Copenhagen and surroundings'', that does not correspond to an official region.
```

## 17. Evaluation, Error prevention

**Find:**
```latex
Numeric inputs have a minimum of zero, which prevents negative income, savings or debt.
```

**Erstat med:**
```latex
Numeric inputs have a minimum of zero, which prevents negative income, savings or debt, and a home size typed outside 40--200\,m\textsuperscript{2} is corrected to the nearest allowed value.
```

## 18. Evaluation, Recognition rather than recall

**Find:**
```latex
rather than requiring the user to look it up elsewhere.
```

**Erstat med:**
```latex
rather than requiring the user to look it up elsewhere. The card that is not selected shows the hint ``Show the trend'', so it is visible that the cards can be clicked.
```

## 19. Evaluation, Aesthetic and minimalist design

**Find:**
```latex
\textbf{Aesthetic and minimalist design.} The layout uses white cards, a single sequential colour scale and a small, consistent colour palette, with no decorative chart elements, which keeps the data-ink ratio high.
```

**Erstat med:**
```latex
\textbf{Aesthetic and minimalist design.} The layout uses white panels on a light blue background, four text sizes, a single sequential colour scale and a small, consistent colour palette, with no decorative chart elements, which keeps the data-ink ratio high. Titles are short, captions are one line, and longer explanations are placed behind (i) icons.
```

## 20. Evaluation, Help and documentation

**Find:**
```latex
\textbf{Help and documentation.} The only documentation in the interface is the one-line source note under each panel. There is no in-app help explaining the loan assumptions or the map's colour encoding beyond the colour bar title.
```

**Erstat med:**
```latex
\textbf{Help and documentation.} Short explanations with sources are available behind (i) icons next to the maximum purchase price and under the chart and the map. They cover the loan assumptions, the map's colour encoding and the statistical terms. There is no general help page.
```

## 21. Discussion, Use scenario

**Find:**
```latex
sees that the price per m\textsuperscript{2} has risen by almost 39\,\% since 2022, while the number of flats for sale has fallen.
```

**Erstat med:**
```latex
sees that the price per m\textsuperscript{2} has risen by almost 24\,\% since 2022 after adjusting for inflation, while the number of flats for sale has fallen.
```

## 22. Discussion, Use scenario (kortet)

**Find:**
```latex
She selects the region and property type on the map, sets the home size to 60\,m\textsuperscript{2} and sees which municipalities in the capital region are within her budget.
```

**Erstat med:**
```latex
The map follows her choice of region and property type, so she only sets the home size to 60\,m\textsuperscript{2} and reads in the map title how many municipalities in the capital region are within her budget.
```

## 23. Limitations, BM010 mod BM011

**Find:**
```latex
based on postcode-level BM010 data that the dashboard's map does not currently use.
```

**Erstat med:**
```latex
based on postcode-level data from Finans Danmark (BM011~\cite{finansdanmark2026bm011}) that the dashboard's map does not currently use.
```

## 24. Limitations, panelerne og equal-area

**Find:**
```latex
Finally, the two panels currently operate independently, so the user has to select the region in both.
```

**Erstat med:**
```latex
The link between the panels is one-way: the left panel's region drives the map, but changing the area on the map does not update the market overview. Finally, the map uses the Web Mercator projection of the web map library rather than an equal-area projection. For a country the size of Denmark the distortion is small, but areas in the far north appear about 18\,\% larger than areas of the same size in the far south.
```

## 25. Future work

**Find:**
```latex
The two panels could be linked, so that selecting a region on the map also updates the market overview.
```

**Erstat med:**
```latex
The link between the panels could be made two-way, so that selecting an area on the map also updates the market overview.
```

## 26. Acknowledgements (kommentar)

**Find:**
```latex
Left commented out; see NATRAPPORT.md.}
```

**Erstat med:**
```latex
Left commented out.}
```

## 27. Visual Design, Shneiderman (boligtype er nu to knapper)

**Find:**
```latex
dropdowns filter by region and property type,
```

**Erstat med:**
```latex
a dropdown filters by region and two buttons by property type,
```

## 28. Loan calculator (lommeregneren siger nu, hvilken grænse der bremser)

**Find:**
```latex
The calculator shows the maximum purchase price together with the resulting loan and down payment (Figure~\ref{fig:teaser}e).
```

**Erstat med:**
```latex
The calculator shows the maximum purchase price together with the resulting loan and down payment (Figure~\ref{fig:teaser}e), and a short sentence states which of the two limits applies. Without it, a user with a high income but little savings would see a low maximum price and could take it for an error.
```

## references.bib

**Ret** `@inproceedings{li2018homeseeker,` til `@article{li2018homeseeker,` (det er en tidsskriftartikel).

**Tilføj nederst:**
```bibtex
@misc{finansdanmark2026bm011,
	title        = {{BM011: Ejendomspriser p{\aa} boligmarkedet efter postnummer}},
	author       = {{Finans Danmark}},
	year         = 2026,
	howpublished = {\url{https://rkr.statistikbank.dk}},
	note         = {Realised sales price per m$^2$ by postcode. Accessed: TODO date. TODO: check exact table title}
}

@misc{dst2026pris01,
	title        = {{PRIS01: Forbrugerprisindeks (2025=100) efter varegruppe og enhed}},
	author       = {{Danmarks Statistik}},
	year         = 2026,
	howpublished = {\url{https://www.statistikbanken.dk/PRIS01}},
	note         = {Accessed: 19 December 2026. Monthly index, averaged per quarter}
}

@misc{finanstilsynet2023vejledning,
	title        = {{Vejledning til bekendtg{\o}relse nr.\ 944 af 21.\ juni 2022 om god skik for boligkredit (VEJ nr.\ 9458 af 1.\ juni 2023)}},
	author       = {{Finanstilsynet}},
	year         = 2023,
	howpublished = {\url{https://www.retsinformation.dk/eli/retsinfo/2023/9458}},
	note         = {States that a down payment of 5\,\% of the price is by default seen as suitable (comments to \textsection\ 21, stk.\ 3)}
}
```

## Ikke rettet (skal I selv beslutte)

- Forfatternavne (`Firstname Lastname`)
- Konklusionens `\todo` og Acknowledgements
- Titel
- Nyt screenshot `dashboardOverview.png` til Figure 1. Billedteksten passer til det nye dashboard
- Efter nyt screenshot: kompilér og tjek, at side 1 ikke er for fuld (billedteksten er 2 linjer længere)
- `finansdanmark2026bm011`: tjek den præcise tabeltitel i statistikbanken
