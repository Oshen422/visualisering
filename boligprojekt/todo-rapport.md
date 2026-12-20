# TODO: EuroVis short paper (boligdashboard)

Sidst opdateret: 2026-12-20 11:55 (oprydning: arkiv-mappe og kommandoer til at flytte gamle filer, .gitignore)

Regler for filen: Claude opdaterer den hver gang rapporten eller dashboardet ændres. Åbne punkter står øverst under "Åbent". Når et punkt er gjort, får det et grønt flueben (✅) og flyttes ned under "Løst", i samme kategori som det stod i. Nyeste står øverst i hver løst kategori.

# Åbent

## Mangler (skal gøres af jer)

- [ ] **Forfatternavne.** `Firstname Lastname` står to gange i `\author`
- [ ] **Kompilér og tjek sidetal** (kurset siger 3 til 6 sider). Ny Evaluation-sektion kan have gjort den for lang. Forkort evt. Evaluation-listen
- [ ] **Acknowledgements.** Udkommenteret nederst i `paper.tex`. Aktivér og tak vejleder, eller slet
- [ ] **Konklusion.** Fjern `\todo` når dashboardet er endeligt (det er det nu, set fra min side)
- [ ] **Titel.** Nuværende er beholdt. Alternativer: "Can I Afford It? A Dashboard Connecting Danish Housing Prices to Personal Finances" eller "From Market Overview to Budget: An Interactive Dashboard for the Danish Housing Market"

## Små rettelser i teksten

Obs: `paper.tex` i repoet er en gammel kopi af Overleaf-dokumentet, så linjenumre herunder kan være anderledes i Overleaf. Søg på sætningerne i stedet.

- [ ] **Terminology: dashboardet forklarer nu begreberne (nyt, 20. december).** Afsnittet siger, at grænsefladen ikke forklarer "realised sales price" og "homes for sale", og henviser til `NATRAPPORT.md`. Begge dele er forkerte nu, for forklaringerne ligger bag ⓘ. Find: "The interface does not currently explain these terms in place; we suggest adding short explanations or tooltips to the dashboard, and describe this suggestion in \texttt{NATRAPPORT.md} rather than changing the dashboard code here." Erstat med: "The dashboard explains both terms in short tooltips, shown when the user hovers over or clicks the (i) icon next to the chart and map captions." Fjern også `NATRAPPORT.md` i den udkommenterede Acknowledgements-linje
- [ ] **Rapporten skal beskrive det nye dashboard (samlet, 20. december).** Tjek Figure 1, billedteksten, Evaluation og Accessibility for:
  - Kortets farver: blå efter pris inden for budget, grå over budget, hvid med mørk kant uden salg (ikke orange kant). Billedtekst (g): "an orange outline marks the municipalities within the user's budget" → "municipalities within the user's budget are coloured by price, and municipalities over the budget are grey"
  - Kortets titel er nu svaret, fx "55 of 77 municipalities within your budget"
  - Grafen hedder "Sales price per m²" og kan ikke skjules. Kortene viser "Show the trend" og "Shown in the chart" (før: "Click to show or hide the trend")
  - Lyseblå baggrund, mørkeblå tekst, blå slider, kun 3 skriftstørrelser
  - Forklaringer med kilder bag ⓘ. Kan nævnes i Evaluation under "Aesthetic and minimalist design"
- [ ] **Paneler hænger nu sammen.** Limitations siger "the two panels currently operate independently, so the user has to select the region in both". Det passer ikke længere: boligtype er fælles, og regionen til venstre styrer kortet. Ret også billedteksten til Figure 1 ((a), (d), (f)) og scenariet ("She selects the region and property type on the map"). Udkast er sendt til drengene (19. december)
- [ ] **Dashboardet er på engelsk.** Evaluation, heuristikken "Match with the real world", siger "The interface is in Danish". Ret til, at grænsefladen er på engelsk, mens regions-, kommune- og kildenavne er de danske originaler fra Finans Danmark
- [ ] **Deflaterede tal.** Eksemplet siger "risen by almost 39 %". Det er den nominelle stigning (+38.8 %, Region Hovedstaden, ejerlejligheder, 2022Q1 til 2026Q2). I faste 2026Q2 priser er den +23.5 %. Ret til "almost 24 %" eller "about 23.5 % in real terms", og skriv at priserne er deflateret med forbrugerprisindekset
- [ ] **Kilde PRIS01 i `references.bib`:** Danmarks Statistik, Forbrugerprisindeks (PRIS01, 2025=100), hentet 19. december 2026. Beskriv metoden i Data-afsnittet: kvartalsgennemsnit af månedsindekset, priser omregnet til 2026Q2 priser. Nævn, at kortet (gennemsnit af de seneste 4 kvartaler) stadig er nominelt, fordi det er et øjebliksbillede uden tidsudvikling
- [ ] **Kilde til 5 % udbetaling.** Hvis rapporten nævner 5 % udbetaling, så citér Finanstilsynets vejledning (VEJ nr. 9458 af 1. juni 2023), ikke bekendtgørelsen, for bekendtgørelsen nævner ikke 5 %. Tilføj den i `references.bib`. Tjek også rapportens "§ 21, stk. 4" om gældsfaktoren: i den nuværende bekendtgørelse (BEK nr. 1443/2025) hedder reglerne § 19, og i vejledningen ligger gældsfaktoren under § 21, stk. 5 (gammel nummerering). Jeg har ikke set kilden `finanstilsynet2025`, så den kan godt være rigtig
- [ ] **BM010 mod BM011.** Limitations siger "postcode-level BM010 data", men postnummerfilen er BM011 (se `fetch_finansdk.py` og Kilder-dokumentet). Ret teksten og tilføj BM011 i `references.bib`
- [ ] **Equal-area.** Kortet bruger Web Mercator, og forelæsning 9 siger helst equal-area. Skriv det som begrænsning (Danmark er lille, så forvrængningen er minimal)
- [ ] **Udbudspriser.** Intro siger udbudspriser er "typically well above" salgspriser uden kilde. Data-afsnittet siger kun "higher". Gør det ens, eller tilføj kilde (fx Boligsiden)

## Dashboard, mere polering (fra pensum)

- [ ] **Tag nye screenshots til Figure 1.** Dashboardet ser helt anderledes ud end i rapporten. Tag dem efter de sidste ændringer er committet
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

- [ ] **Flyt gamle filer til `arkiv/` (kommandoer klar, 20. december).** Mappen `boligprojekt/arkiv/` er oprettet med en `README.md`. Kør fra mappen `visualisering`:
  ```
  git mv boligprojekt/app.py boligprojekt/fetch_ejen77.py boligprojekt/ejen77.csv boligprojekt/boligpriser_dashboard.ipynb boligprojekt/arkiv/
  git mv "boligprojekt/begynde projekt.ipynb" boligprojekt/arkiv/
  git mv boligprojekt/visualisering_rapport/paper.tex.orig boligprojekt/visualisering_rapport/NATRAPPORT.md boligprojekt/arkiv/
  ```
  Obs: `begynde projekt.ipynb` fylder stadig 9 MB i git-historikken, også efter flytningen. Det kræver omskrivning af historikken at fjerne, og det er ikke det værd
- [ ] **Commit og push de sidste ændringer.** Ikke committet endnu: `boligoverblik.py` (grafens titel, symboler fjernet), `dashboard.py` (kilde i ⓘ), `README.md` (arkiv i filtabellen), `.gitignore` og `todo-rapport.md`. Ny fil: `arkiv/README.md` (og de flyttede filer). Jeg pusher ikke selv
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

- ✅ Kilde-URL'er til Nordea, Danske Bank og Boligsiden opdateret
- ✅ Alle `\cite`-nøgler findes i `references.bib`
- ✅ Gældsfaktor 4: kilde er Finanstilsynets vejledende udtalelse om § 21, stk. 4 (`finanstilsynet2025`)
- ✅ Brønshøj mod centrum: rettet til ca. DKK 30.000 (postnr. 1000 mod 2700, ejerlejligheder, 2026K2)
- ✅ 39 % stigning i Hovedstaden: bekræftet som nominel tal (45.092 til 62.583 kr./m², +38,8 %). Reelt er den +23,5 %, se Deflatering under Dashboard
- ✅ Perioder og boligtyper matcher datafilerne (2022K1 til 2026K2, 2025K3 til 2026K2 for kommuner)
- ✅ DKK 500.000 udbud mod salgspris: fjernet, ingen udbudspriser i data

## Dashboard, mere polering, løst

- ✅ **"Kortet er nominelt" og "Equal-area" flyttet (20. december):** de handler om rapporten, så de står nu under Små rettelser. "Kortet er nominelt" var en dublet af PRIS01-punktet og er lagt sammen med det
- ✅ **Symbolerne ▼ og ● fjernet (20. december):** teksten under kortene er nu kun "Show the trend" og "Shown in the chart". Ændring i `boligoverblik.py`. Ikke committet i git endnu
- ✅ **Grafens titel strammet op (20. december):** titlen er fed, undertitlen er lysere blå, titlen står helt ude til venstre på linje med teksten over, og den tomme plads over titlen er mindre. Ændring i `boligoverblik.py`. Ikke committet i git endnu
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

- ✅ **Kilde til 5 % udbetaling i ⓘ (20. december):** slået op. Bekendtgørelsen om god skik for boligkredit (nu BEK nr. 1443 af 27. november 2025, i kraft 1. januar 2026, § 19, stk. 3) siger kun "en passende udbetaling" og nævner ikke 5 %. Tallet står i Finanstilsynets vejledning til bekendtgørelsen (VEJ nr. 9458 af 1. juni 2023, under § 21, stk. 3 i den gamle nummerering): 5 % af købesummen ses som udgangspunkt som passende. Samme vejledning siger, at en gældsfaktor over 4 anses for høj (under § 21, stk. 5). ⓘ-teksten i `dashboard.py` er rettet til den kilde. Ikke committet i git endnu
- ✅ **Tooltips med forklaring af "realised sales price" og "homes for sale" (20. december):** ligger nu bag ⓘ ved grafens og kortets billedtekst, med kilder. Se "Mindre tekst efter tommelfingerregler" under Dashboard

## Repo, oprydning (boligprojekt), løst

- ✅ **`.gitignore` udvidet (20. december):** `**/.claude/settings.local.json` er tilføjet, så personlige Claude-indstillinger ikke kommer med ved et `git add .`. Testet med `git check-ignore`: `settings.local.json` ignoreres, `settings.json` gør ikke. Ikke committet i git endnu
- ✅ **Dagens første ændringer er pushet (20. december, commit `2dccb50`):** lokal `main` og GitHubs `main` er ens. Commit'en indeholder `stil.py`, `assets/stil.css`, `samlet.py`, `boligoverblik.py`, `dashboard.py`, `README.md`, `todo-rapport.md` og `cpi_kvartal.csv`. Tjekket i `.git` på Oscars computer
- ✅ **Commit og push (19. december, ca. 17:08):** Oscar har pushet til `main`. Det dækker deflatering, `cpi_kvartal.csv`, engelsk interface, ny x-akse, `README.md`, `requirements.txt` og det nye grå/blå kort i `dashboard.py`
- ✅ **Merge `natarbejde` til `main`** (fast-forward, 19. december). Rapporten, oversættelsen og oprydningen ligger nu på `main`
- ✅ `README.md` oprettet i `boligprojekt` (på engelsk): kørsel, filtabel, opdatering af data. Filtabellen har nu også `stil.py` (20. december)
- ✅ `requirements.txt` oprettet i `boligprojekt` (dash, plotly, pandas, requests, med minimumsversioner, ikke låst). Dashboardet er testet med de laveste versioner. Installér med `pip install -r requirements.txt`
- ✅ **Libraries:** tjekket i kursusmaterialet (slides og forelæsninger). Der er ingen regler om forbudte libraries, og slides peger på Dash og Plotly. Dashboardet bruger dash, plotly, pandas og standardbiblioteket, og hentescriptet bruger også requests. Jeg har ikke set selve opgavebeskrivelsen, så hvis I vil være helt sikre, så spørg underviseren
- ✅ `.gitignore` i repoets rod med `__pycache__/`, og `.pyc`-filerne er fjernet fra git (commit 700b073 på `natarbejde`)
- ✅ Forældede kommentarer i `dashboard.py` rettet (ingen henvisning til `hoejre_side.py` og `app.py`, gældsfaktoren henviser til Finanstilsynet)
