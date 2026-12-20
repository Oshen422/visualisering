# TODO: EuroVis short paper (boligdashboard)

Sidst opdateret: 2026-12-20 21:10 (Overleaf er den ældste version, kopiér hele filen)

Regler for filen: Claude opdaterer den hver gang rapporten eller dashboardet ændres. Åbne punkter står øverst under "Åbent". Når et punkt er gjort, får det et grønt flueben (✅) og flyttes ned under "Løst", i samme kategori som det stod i. Nyeste står øverst i hver løst kategori.

# Åbent

## Mangler (skal gøres af jer)

- [ ] **Forfatternavne.** Én `Firstname Lastname` mangler stadig. Overvej, om "(Oshen25)" efter Oscars navn skal stå i en afleveret rapport
- [ ] **Kompilér og tjek sidetal** (kurset siger 3 til 6 sider). Repo-kopien fylder 5 sider (før 4), hvor side 5 kun er kilder. Testet med et pladsholderbillede, så tjek igen med det rigtige screenshot. Toppen af side 1 er 18 pt for høj, fordi billedteksten til Figure 1 er længere
- [ ] **Acknowledgements.** Udkommenteret nederst i `paper.tex`. Aktivér og tak vejleder, eller slet
- [ ] **Konklusion.** Fjern `\todo` når dashboardet er endeligt (det er det nu, set fra min side)
- [ ] **Titel.** Nuværende er beholdt. Alternativer: "Can I Afford It? A Dashboard Connecting Danish Housing Prices to Personal Finances" eller "From Market Overview to Budget: An Interactive Dashboard for the Danish Housing Market"

## Små rettelser i teksten

- [ ] **Kopiér hele `paper.tex` og `references.bib` fra repoet ind i Overleaf (vigtigst, 20. december).** Overleaf er den ældste version: den er identisk med `arkiv/paper.tex.orig`, bortset fra Oscars navn i forfatterlisten. Den mangler derfor Evaluation, Terminology, Li et al. og Rudolph et al., Finanstilsynet-kilderne, deflateringen og alle dagens rettelser, og har stadig 13 `\todo`. Repoets version har kun 1 `\todo` (konklusionen). Oscars navn fra Overleaf er sat ind i repoets `paper.tex`, så intet går tabt ved at kopiere. Listen med "find og erstat" er afløst, fordi mange af sætningerne ikke findes i Overleaf. Husk også `references.bib`, ellers mangler 7 kilder. Tjek, at `dashboardOverview.png` stadig ligger i Overleaf
- [ ] **Tjek tabeltitlen for BM011** i `references.bib` (`finansdanmark2026bm011`). Den er skrevet ud fra `fetch_finansdk.py`, ikke slået op i statistikbanken

## Dashboard, mere polering (fra pensum)

- [ ] **Kortet følger ikke venstre region ved start (fundet 20. december).** Venstre panel starter på Region Hovedstaden, men kortet starter på hele landet, fordi koblingen kun reagerer, når regionen ændres (`prevent_initial_call=True` i `samlet.py`). Rapportens scenarie siger, at kortet følger regionen. En lille rettelse i `samlet.py` løser det
- [ ] **Tjek dashboardet på de andres maskiner** (`python samlet.py`, `localhost:8050`). Dagens ændringer (slider, ⓘ, titler, baggrund) er kun testet i Dash 4, ikke i Dash 2.9

## Valgfrit

- [ ] **Mobilvisning (smal skærm, 390 px).** Kortet er klippet i venstre side (zoom i `udsnit()` regner med 560 px bredde), farveskalaen fylder meget. Kun relevant hvis nogen åbner dashboardet på telefon
- [ ] **Rigtig brugertest** med 3 til 5 personer. Evalueringen er kun en heuristisk gennemgang lavet af forfatterne
- [ ] **Ens regionsnavne på begge sider** ("Whole country" og "Copenhagen and surroundings" findes kun til højre)
- [ ] **Loading-indikator** på kortet
- [ ] **Gem valgt filter i URL** (`dcc.Location`)
- [ ] **Låneberegner:** rente, gebyrer og månedlig ydelse. Kræver kilde til rente, tal for gebyrer og et løbetids-input. Nævnt i Future Work
- [ ] **Knappernes blå (`#2a78d6`)** har kontrast 4.4 på hvid, lige under grænsen på 4.5. Gør den lidt mørkere, hvis I vil være helt inden for

## Repo, oprydning (boligprojekt)

- [ ] **README, eksportskridt:** trinene til de manuelle eksporter (`Lejlighed(1).csv`, `parcel_rækkehus.csv`, `udbud010.csv`) er skrevet ud fra filernes indhold og koden, ikke ud fra at klikke i Finans Danmarks statistikbank. Ret dem, hvis menuerne er anderledes
- [ ] **`debug=False`** i `samlet.py` helt til sidst, hvis I vil have det helt rent til aflevering (nu: `debug=True, dev_tools_ui=False`)
- [ ] **Branchen `natarbejde`** er flettet ind i `main` og kan slettes. Den findes både lokalt og på GitHub (`git branch -d natarbejde` og `git push origin --delete natarbejde`). På GitHub ligger også en gammel branch `samling`
- [ ] **Omdøb** `Lejlighed(1).csv` og `parcel_rækkehus.csv` til noget uden parentes og æ (kræver ret i `boligoverblik.py` og i filtabellen i `README.md`)
- [ ] **Poster** til postersessionen: ikke fundet i repoet

# Løst

## Mangler (skal gøres af jer), løst

- ✅ Evalueringssektion: heuristisk evaluering efter Nielsens 10 heuristikker
- ✅ Forklaring af begreber: Terminology-afsnit i rapporten
- ✅ Akademiske referencer: Li et al. 2018 (HomeSeeker) og Rudolph et al. 2009 (FinVis)
- ✅ Målgruppe indsnævret til førstegangskøbere

## Små rettelser i teksten, løst

- ✅ **Rapporten opdateret i repo-kopien (20. december):** 26 rettelser i `paper.tex` og 4 i `references.bib`. Tjekket: kompilerer uden fejl og uden manglende kilder, alle gamle formuleringer er væk, og alle nye er med. Filerne på Oscars computer er identiske med mine. Pushet 20. december (ligger på GitHub, senest commit `57160ff`). Rettelserne:
  - Figure 1, billedtekst: nyt kort (blå, grå, hvid), kortets titel, delte valg, faste priser, mærkat på seneste punkt, ⓘ
  - Abstract: priser justeret for inflation
  - Intro: "typically well above" → "typically higher than", så det passer med Data-afsnittet
  - Data: faste 2026Q2 priser, nyt afsnit om deflatering med PRIS01, og at kortet er nominelt
  - Loan calculator: 5 % udbetaling med kilde til Finanstilsynets vejledning (VEJ nr. 9458/2023)
  - Visual Design: venstre panel (grafen kan ikke skjules, kort skifter graf, mærkat), højre panel (kortet følger venstre region, titel med svaret, grå over budget, hvid uden salg), nyt afsnit "Text and explanations"
  - Accessibility: grå over budget i stedet for orange kant, ærligt om at lyseblå og grå kan ligne hinanden i gråtoner, kontrast på mindst 7:1
  - Terminology: begreberne forklares nu i ⓘ, `NATRAPPORT.md` fjernet
  - Evaluation: engelsk interface, delte valg, ens regionsnavne på engelsk, m² holdes inden for 40 til 200, "Show the trend" som hint, tre skriftstørrelser, ⓘ med kilder som hjælp
  - Scenario: "almost 39 %" → "almost 24 % after adjusting for inflation", kortet følger regionen
  - Limitations: BM010 → BM011 med kilde, koblingen er envejs, Web Mercator i stedet for equal-area (op til ca. 18 % større areal i nord)
  - Future work: tovejs kobling mellem panelerne
  - Acknowledgements-kommentar: `NATRAPPORT.md` fjernet
  - `references.bib`: nye kilder `dst2026pris01`, `finanstilsynet2023vejledning`, `finansdanmark2026bm011`, og `li2018homeseeker` rettet fra `@inproceedings` til `@article`
- ✅ Kilde-URL'er til Nordea, Danske Bank og Boligsiden opdateret
- ✅ Alle `\cite`-nøgler findes i `references.bib`
- ✅ Gældsfaktor 4: kilde er Finanstilsynets vejledende udtalelse om § 21, stk. 4 (`finanstilsynet2025`)
- ✅ Brønshøj mod centrum: rettet til ca. DKK 30.000 (postnr. 1000 mod 2700, ejerlejligheder, 2026K2)
- ✅ 39 % stigning i Hovedstaden: bekræftet som nominel tal (45.092 til 62.583 kr./m², +38,8 %). Reelt er den +23,5 %, se Deflatering under Dashboard
- ✅ Perioder og boligtyper matcher datafilerne (2022K1 til 2026K2, 2025K3 til 2026K2 for kommuner)
- ✅ DKK 500.000 udbud mod salgspris: fjernet, ingen udbudspriser i data

## Dashboard, mere polering, løst

- ✅ **Nyt screenshot til Figure 1 (20. december):** `dashboardOverview.png` er taget af det nye dashboard i høj opløsning (4320 x 3282 px) med blå mærker (a) til (g) på billedet. Mærkerne passer med billedteksten i `paper.tex`, som ikke skulle ændres. Oscar har lagt billedet i Overleaf og kompileret, og Figure 1 ser rigtig ud. Billedet ligger både i Overleaf og i repoet (`visualisering_rapport/dashboardOverview.png`, pushet i commit `57160ff`). Tjek stadig sidetallet (se Mangler)
- ✅ **Lommeregneren siger, hvilken grænse der bremser (20. december):** maks-prisen så ud til at stoppe ved 4 mio. uanset indkomst. Det var ikke en fejl: med 200.000 kr. i opsparing og 5 % udbetaling er grænsen 200.000 ÷ 0,05 = 4 mio. Men det lignede en fejl, så under resultatet står der nu fx "Limited by your savings: the down payment must be at least 5% of the price. With more savings, your income would allow up to DKK ...", "Limited by your income: you can borrow at most 4 x your income minus other debt." eller, uden opsparing, "You need savings for the down payment". Ny funktion `begraensning()` i `dashboard.py`. Testet med 5 tilfælde (normal, meget høj indkomst, høj opsparing, ingen opsparing, høj gæld). Rapporten har fået én sætning om det i Loan calculator (rettelse nr. 28 i `rettelser-til-overleaf.md`), og den kompilerer stadig (5 sider). Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Boligtype som to knapper, kortere navne, ingen søgefelter (20. december, efter feedback):** boligtype er nu to knapper ved siden af hinanden ("Flats" og "Houses") i stedet for en dropdown (`dcc.RadioItems` med CSS i `assets/stil.css`), så begge valg ses, og ét klik skifter. Den fulde betydning (ejerlejligheder, parcel- og rækkehuse) står i en ny ⓘ ved labelen. Søgefeltet er slået fra i alle dropdowns (`searchable=False`). Rapporten er rettet ("a dropdown filters by region and two buttons by property type"), og rettelsen er tilføjet som nr. 27 i `rettelser-til-overleaf.md`. Testet i headless Chrome: begge paneler skifter, ingen fejl i siden. Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Kortets titel siger "with sales" (20. december, efter feedback fra Gemini):** titlen er nu fx "55 of 77 municipalities with sales are within budget", så det er tydeligt, hvorfor der ikke står 98. Rettet i `dashboard.py`, i `paper.tex` (Visual Design) og i `rettelser-til-overleaf.md`. Rapporten kompilerer stadig (5 sider). Fravalgt fra samme feedback: dynamisk farveskala (rapporten argumenterer for en fast skala, så farver kan sammenlignes) og tusindtalsseparator i felterne (kræver tekstfelter, og "600.000" kan tolkes som 600). Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Fejl: beløb, der ikke gik op i 10.000, blev røde (20. december):** indkomst, opsparing og anden gæld havde `step=10000`, så browseren kaldte fx 599.000 ugyldigt, farvede feltet rødt og sendte ingen værdi, og så regnede lommeregneren med 0. Nu har felterne `step="any"`, og +/− knapperne er fjernet fra de tre felter (CSS i `assets/stil.css`), så alle beløb kan tastes. Negative tal er stadig ugyldige (`min=0`). Testet i headless Chrome: 599.000, 555.555 og 450.000 giver de rigtige købspriser. m²-feltet er uændret. Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Større sidetitel (20. december):** sidetitlen "The housing market in Denmark" er nu 28 px (ny størrelse `TITEL` i `stil.py`), så den skiller sig ud fra panelernes overskrifter på 20 px. Før havde den samme størrelse som dem. Der er nu 4 størrelser: 12, 14, 20 og 28 px. Forslag fra Oscars kæreste. Rapporten er rettet fra "three" til "four text sizes" i `paper.tex` og i `rettelser-til-overleaf.md`, og den kompilerer stadig (5 sider). Testet i headless Chrome. Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **"Kortet er nominelt" og "Equal-area" flyttet (20. december):** de handler om rapporten, så de står nu under Små rettelser. "Kortet er nominelt" var en dublet af PRIS01-punktet og er lagt sammen med det
- ✅ **Symbolerne ▼ og ● fjernet (20. december):** teksten under kortene er nu kun "Show the trend" og "Shown in the chart". Ændring i `boligoverblik.py`. Pushet 20. december (commit `556ec72`)
- ✅ **Grafens titel strammet op (20. december):** titlen er fed, undertitlen er lysere blå, titlen står helt ude til venstre på linje med teksten over, og den tomme plads over titlen er mindre. Ændring i `boligoverblik.py`. Pushet 20. december (commit `556ec72`)
- ✅ **Mindre tekst efter tommelfingerregler (20. december):** 5 ændringer. (1) Kortets svar er nu titlen i 20 px, fx "55 of 77 municipalities within your budget", med en lille undertitel "Owner-occupied flats, 80 m², latest 4 quarters". (2) Grafens titel er kort ("Sales price per m²" og "Homes for sale") med enheden som undertitel, og y-aksen hedder "DKK per m²". (3) Billedteksterne er på 1 linje, og forklaringerne ligger bag ⓘ. Boksen vises med det samme ved hover og ved klik/tryk, og lukker ved klik et andet sted (egen CSS i ny fil `assets/stil.css`, som Dash indlæser af sig selv, ingen ny pakke. Første version brugte browserens `title`-tooltip, som var for langsom og ikke reagerede på klik. Anden version havde CSS'en i `samlet.py`, og så stod teksten fremme hos Oscar, fordi siden blev genindlæst uden CSS. Nu er teksten også skjult i koden, så den aldrig står fremme, selv hvis CSS'en mangler). Boksene åbner opad, og den ved kortet åbner mod venstre, så de ikke går ud over siden (testet ved 1024, 1280 og 1400 px). Baggrund og blå slider ligger også i `assets/stil.css` nu. Hver ⓘ har sin kilde: BM010, UDB010, PRIS01 og Finanstilsynet. Lånereglen er flyttet til ⓘ ved "Your maximum purchase price". (4) Seneste værdi står direkte til højre for det sidste punkt i grafen. (5) Kildelinjerne er på 1 linje. Perioden 2025Q3 til 2026Q2 står kun i ⓘ, synligt står "latest 4 quarters" (data slutter i juni, så "last 12 months" ville være forkert). Testet i headless Chrome: alle regioner og begge boligtyper (mærkaten klippes ikke ved 1280, 1024 og 910 px), meget lav indkomst ("0 of 11"), ingen fejl i siden. Pushet 20. december (commit `2dccb50`)
- ✅ **Blå slider (20. december):** slideren til boligstørrelse er nu blå (`ACCENT #2a78d6`, samme blå som linjen i grafen) i stedet for Dash' lilla standardfarve. Sat med lidt CSS (nu i `assets/stil.css`) (Dash 4 bruger en farvevariabel, ældre Dash bruger `rc-slider`-klasser, begge er med). Testet i Dash 4: bjælke og knap er `rgb(42, 120, 214)`. Ikke testet i Dash 2.9. Pushet 20. december (commit `2dccb50`)
- ✅ **Blå tekst (20. december):** al tekst er nu mørkeblå i tre styrker i stedet for sort og grå: `INK #00008F` (almindelig tekst, overskrifter, tal, valgt af Oscar), `MUTED #2E2EA0` (forklaringer og billedtekster) og `SOFT #4A4AB0` (kilder). Kontrast på hvid er 15.0, 10.4 og 7.2 til 1 (grænsen er 4.5), og på den lyseblå baggrund 12.8, 8.8 og 6.2. Samme farve i graf og kort. Defineret i `stil.py`. Pushet 20. december (commit `2dccb50`)
- ✅ **Grafen kan ikke længere skjules (20. december):** et klik på det valgte kort lukker ikke længere grafen, så venstre panel ikke bliver kortere end højre. Kortene skifter kun mellem "Homes for sale" og "Sales price per m²". Teksten under det valgte kort blev "Shown in the chart", og under det andet "Show the trend" (symbolerne er fjernet senere) ("Hide the trend" findes ikke mere). Ændring i `boligoverblik.py`, testet med klik på begge kort i headless Chrome. Pushet 20. december (commit `2dccb50`)
- ✅ **Paneler lige høje (20. december):** de to paneler strækkes nu til samme højde, når de ligger ved siden af hinanden (målt 997 og 997 px ved 1280 px bredde). Når de ligger under hinanden, har de hver deres højde. Ændring i `samlet.py`, `boligoverblik.py` og `dashboard.py`. Pushet 20. december (commit `2dccb50`)
- ✅ **Lyseblå sidebaggrund (20. december):** siden har nu lyseblå baggrund (`BAGGRUND = #E6EDF7` i `stil.py`) og hvide paneler (`PANEL`). Den blå er kun brugt uden for panelerne, så den ikke blandes med datafarverne (blå skala, grå over budget, hvid uden salg). Sat på `<body>` i `assets/stil.css`, så den også dækker kanten. Pushet 20. december (commit `2dccb50`)
- ✅ **Layout ved 150 % zoom (20. december):** de to kort i venstre panel ligger nu ved siden af hinanden (før stakkede de, fordi kortene var for brede), med mindre luft indeni. Højre panel har samme baggrund og padding som venstre, så toppene står ens, og `maxWidth` på højre panel er fjernet, så panelerne er lige brede, når de ligger under hinanden. Labelen er kortet til "Gross income (DKK/year)", og tal-felterne står på linje. Testet i headless Chrome ved 1280, 1024, 910 og 1400 px bredde. Pushet 20. december (commit `2dccb50`)
- ✅ **Dash' udviklermenu skjult (20. december):** `samlet.py` kører nu `app.run(debug=True, dev_tools_ui=False, port=8050)`. Menuen er væk fra screenshots, men serveren genindlæser stadig koden af sig selv, når en fil ændres (testet: ingen menu i siden, og ændret tekst kom med efter filændring). Første version brugte `debug=False`, som slog genindlæsningen fra. Pushet 20. december (commit `2dccb50`)
- ✅ **Kun 3 skriftstørrelser (20. december):** 12 px (billedtekster, kilder, forklaring, akser og hover), 14 px (labels, inputs, statuslinjer, kortenes titler, diagramtitler) og 20 px (sidetitel, panelernes overskrifter og de store tal). Før var der 12, 13, 14, 15, 16, 26 plus browserstandarder. Størrelserne ligger i ny fil `stil.py`, som begge paneler henter. Plotly (graf og kort) bruger samme skrifttype som siden. Målt i headless Chrome: præcis 12, 14 og 20 px, bortset fra +/− på tal-felterne (Dash' egne knapper, 16 px). Pushet 20. december (commit `2dccb50`)
- ✅ **Enklere kort med grå over budget (19. december, seneste version):** erstatter den orange kant, striber og tone ned, som alle blev fravalgt. Blå efter pris inden for budget, flad grå (`OVER_BUDGET` i `dashboard.py`) over budget, hvid med mørk kant uden salg. Ingen kanter bruges til at markere budget, så Frederiksberg ikke længere ligner, at den er markeret. Forklaring under kortet: "Grey: over budget." og "White with dark outline: no sales". Hover viser stadig pris og "Over budget" eller "Within budget". Testet i headless Chrome med hele landet, København og omegn, og med meget høj og meget lav indkomst. Pushet 19. december
- ✅ **Striber på kommuner over budget (19. december, afløst af grå over budget):** erstattede den orange kant, som fik Frederiksberg til at ligne, at den var markeret, fordi København omkring den havde en orange kant. Striberne var brede, diagonale og mørkegrå. Hover virkede stadig på stribede kommuner. Forklaring under kortet var "Striped: over budget."
- ✅ **Tydelig tekst under nøgletalskortene (19. december, afløst af "Shown in the chart"):** teksten skiftede mellem "▼ Show the trend" og "▲ Hide the trend", afhængigt af om diagrammet var åbent. Pushet 19. december
- ✅ **Pænere x-akse i linjediagrammet (19. december):** viser kun årstal (2022, 2023 og så videre) ved hver Q1, vandret i stedet for skråt, med titlen "Year (one point per quarter)". Hover viser stadig hele kvartalet (fx 2025Q3). Ændring i `boligoverblik.py`, testet i headless Chrome. Pushet 19. december
- ✅ **Polering fra pensum (19. december):** gitterlinjer i linjediagrammet er lys grå (Tufte, "mute the grid"). Linjediagrammet er åbent fra start (overview first). Kommuner uden data har mørk grå kant, så de kan ses i sort/hvid. Én fælles boligtype-vælger i venstre side styrer begge paneler, og regionvalget i venstre side zoomer også kortet (kortet har stadig sin egen regionvælger med "Whole country" og "Copenhagen and surroundings"). Billedtekst under linjediagrammet og under kortet. Linjediagrammets titel er kortere. Kortets tekst siger nu, at priserne er nominelle
- ✅ **Deflatering (kursets regel 3):** linjediagrammet og nøgletalskortet "Sales price per m²" i venstre panel viser nu faste 2026Q2 priser, og ændringen er "Real change since 2022Q1". Indeks: Danmarks Statistik PRIS01 (2025=100), kvartalsgennemsnit i `boligprojekt/cpi_kvartal.csv`. Tjekket: 2025 gennemsnit er præcis 100,0, og tal for 2016 og 2017 stemmer med DST's egen side. Resultat for ejerlejligheder: Hovedstaden +23.5 %, Sjælland +11.2 %, Midtjylland +0.9 %, Syddanmark -5.2 %, Nordjylland -7.9 %. Parcel-/rækkehuse: Hovedstaden +9.6 %, Sjælland +1.9 %, Midtjylland -1.6 %, Syddanmark -2.0 %, Nordjylland -4.3 %
- ✅ **Zoom og træk slået fra** i linjediagrammet i `boligoverblik.py`
- ✅ **Dashboardet oversat til britisk engelsk** (`samlet.py`, `boligoverblik.py`, `dashboard.py`): alle labels, hover, statuslinjer, titler, fejlbeskeder, kommentarer og docstrings. Beløb vises som "DKK 2,600,000", procent som "+38.8%", kvartaler som "2026Q2" (som i rapporten). Boligtyper vises som "Owner-occupied flats" og "Detached and terraced houses". "Hele landet" hedder "Whole country" og "København og omegn" hedder "Copenhagen and surroundings". Regions- og kommunenavne er stadig de danske originaler. Variabelnavne i koden er stadig danske. Testet med alle regioner, boligtyper og klik på kortene
- ✅ **Tal-felt til m²** ved siden af slideren i `dashboard.py` (Enter i feltet flytter slideren, værdi holdes mellem 40 og 200). Accessibility-afsnittet i rapporten passer nu til koden. Testet i headless Chrome (værdier uden for 40 til 200 bliver rettet), ikke på de andres maskiner
- ✅ **Forklaring til grå kommuner** som signaturlinje under kortet (afløst: den nuværende forklaring er "Grey: over budget." og "White with dark outline: no sales in the latest 4 quarters")

## Valgfrit, løst

- ✅ **Pænere hover i linjediagrammet (20. december):** viste fx "DKK per m²=44,691.0261759", og ved første kvartal kun årstallet ("2024"), fordi Plotly lånte teksten fra x-aksen. Nu står der fx "2024Q1" og "DKK 44,691 per m²", og for udbud "2023Q1" og "3,250 homes for sale". `hovertemplate` med kvartalet som `custom_data` i `boligoverblik.py`. Testet i headless Chrome med punkter i Q1, Q2, Q3 og det seneste kvartal i begge grafer. Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Hånd-markør over linjediagrammet fjernet (20. december):** Plotly viste en hånd, fordi zoom og træk er slået fra, men grafen kan kun hover. Én CSS-linje i `assets/stil.css` (`#bo-linje .nsewdrag.cursor-pointer { cursor: default; }`) giver nu en normal pil. Testet i headless Chrome: markøren er `default`, og hover-teksten vises stadig. Kortet er uændret. Pushet 20. december (ligger på GitHub, senest commit `57160ff`)
- ✅ **Kilde til 5 % udbetaling i ⓘ (20. december):** slået op. Bekendtgørelsen om god skik for boligkredit (nu BEK nr. 1443 af 27. november 2025, i kraft 1. januar 2026, § 19, stk. 3) siger kun "en passende udbetaling" og nævner ikke 5 %. Tallet står i Finanstilsynets vejledning til bekendtgørelsen (VEJ nr. 9458 af 1. juni 2023, under § 21, stk. 3 i den gamle nummerering): 5 % af købesummen ses som udgangspunkt som passende. Samme vejledning siger, at en gældsfaktor over 4 anses for høj (under § 21, stk. 5). ⓘ-teksten i `dashboard.py` er rettet til den kilde. Pushet 20. december (commit `556ec72`)
- ✅ **Tooltips med forklaring af "realised sales price" og "homes for sale" (20. december):** ligger nu bag ⓘ ved grafens og kortets billedtekst, med kilder. Se "Mindre tekst efter tommelfingerregler" under Dashboard

## Repo, oprydning (boligprojekt), løst

- ✅ **Gamle filer flyttet til `arkiv/` og pushet (20. december, commit `556ec72`):** `app.py`, `fetch_ejen77.py`, `ejen77.csv`, `boligpriser_dashboard.ipynb`, `begynde projekt.ipynb`, `paper.tex.orig` og `NATRAPPORT.md` ligger nu i `boligprojekt/arkiv/` med en `README.md`. Flyttet med `git mv`, så historikken følger med. Tjekket i `.git`: filerne ligger kun i `arkiv/`, lokal `main` og GitHubs `main` er ens, og alle filer i commit'en er de nyeste versioner. `settings.local.json` er ikke i git. Den 9 MB notebook fylder stadig i historikken, og det er ikke værd at omskrive den
- ✅ **`.gitignore` udvidet (20. december):** `**/.claude/settings.local.json` er tilføjet, så personlige Claude-indstillinger ikke kommer med ved et `git add .`. Testet med `git check-ignore`: `settings.local.json` ignoreres, `settings.json` gør ikke. Pushet 20. december (commit `556ec72`)
- ✅ **Dagens første ændringer er pushet (20. december, commit `2dccb50`):** lokal `main` og GitHubs `main` er ens. Commit'en indeholder `stil.py`, `assets/stil.css`, `samlet.py`, `boligoverblik.py`, `dashboard.py`, `README.md`, `todo-rapport.md` og `cpi_kvartal.csv`. Tjekket i `.git` på Oscars computer
- ✅ **Commit og push (19. december, ca. 17:08):** Oscar har pushet til `main`. Det dækker deflatering, `cpi_kvartal.csv`, engelsk interface, ny x-akse, `README.md`, `requirements.txt` og det nye grå/blå kort i `dashboard.py`
- ✅ **Merge `natarbejde` til `main`** (fast-forward, 19. december). Rapporten, oversættelsen og oprydningen ligger nu på `main`
- ✅ `README.md` oprettet i `boligprojekt` (på engelsk): kørsel, filtabel, opdatering af data. Filtabellen har nu også `stil.py` (20. december)
- ✅ `requirements.txt` oprettet i `boligprojekt` (dash, plotly, pandas, requests, med minimumsversioner, ikke låst). Dashboardet er testet med de laveste versioner. Installér med `pip install -r requirements.txt`
- ✅ **Libraries:** tjekket i kursusmaterialet (slides og forelæsninger). Der er ingen regler om forbudte libraries, og slides peger på Dash og Plotly. Dashboardet bruger dash, plotly, pandas og standardbiblioteket, og hentescriptet bruger også requests. Jeg har ikke set selve opgavebeskrivelsen, så hvis I vil være helt sikre, så spørg underviseren
- ✅ `.gitignore` i repoets rod med `__pycache__/`, og `.pyc`-filerne er fjernet fra git (commit 700b073 på `natarbejde`)
- ✅ Forældede kommentarer i `dashboard.py` rettet (ingen henvisning til `hoejre_side.py` og `app.py`, gældsfaktoren henviser til Finanstilsynet)
