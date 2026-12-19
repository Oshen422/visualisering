# TODO: EuroVis short paper (boligdashboard)

Sidst opdateret: 2026-12-19 15:15 (gennemgang af hele listen)

Regler for filen: Claude opdaterer den hver gang rapporten ændres. Færdige punkter får et grønt flueben (✅) og flyttes til "Løst" nederst.

## Mangler (skal gøres af jer)

- [ ] **Forfatternavne.** `Firstname Lastname` står to gange i `\author`
- [ ] **Kompilér og tjek sidetal** (kurset siger 3 til 6 sider). Ny Evaluation-sektion kan have gjort den for lang. Forkort evt. Evaluation-listen
- [ ] **Fjern henvisning til `NATRAPPORT.md`** i Terminology-afsnittet i `paper.tex`. Det hører ikke hjemme i en afleveret rapport
- [ ] **Acknowledgements.** Udkommenteret nederst i `paper.tex`. Aktivér og tak vejleder, eller slet
- [ ] **Konklusion.** Fjern `\todo` når dashboardet er endeligt
- [ ] **Titel.** Nuværende er beholdt. Alternativer: "Can I Afford It? A Dashboard Connecting Danish Housing Prices to Personal Finances" eller "From Market Overview to Budget: An Interactive Dashboard for the Danish Housing Market"
- [ ] **Commit og push.** Commit "Implement price deflation using consumer price index and update dashboard layout for improved usability" er lavet på `main` (19. december, 14:50), men ikke pushet. Efter den er disse ændringer lavet og endnu ikke committet: x-aksen og teksten "Show/Hide the trend" i `boligoverblik.py`, samt de nye filer `README.md` og `requirements.txt`. Lav en ny commit og tryk Sync Changes. Sync henter også de andres ændringer først

## Små rettelser i teksten

- [ ] **Dashboardet er nu på engelsk, så rapporten skal ændres.** Evaluation, heuristikken "Match with the real world" (ca. linje 129) siger "The interface is in Danish". Ret til, at grænsefladen er på engelsk, mens regions-, kommune- og kildenavne er de danske originaler fra Finans Danmark. Tjek også, at screenshots og Figure 1 viser den nye engelske version (tag nye)
- [ ] **Knaptekst i rapporten.** Kortene under filtrene viser nu "Show the trend" og "Hide the trend" (før: "Click to show or hide the trend"). Tjek, at Figure 1, billedteksten og Evaluation-afsnittet ikke citerer den gamle tekst
- [ ] Intro (linje 60) siger udbudspriser er "typically well above" salgspriser uden kilde. Data-afsnittet siger nu kun "higher". Gør det ens, eller tilføj kilde (fx Boligsiden)

- [ ] **BM010 mod BM011.** Limitations-afsnittet siger "postcode-level BM010 data", men postnummerfilen er BM011 (se `fetch_finansdk.py` og Kilder-dokumentet). Ret teksten og tilføj BM011 i `references.bib`
- [ ] **Rapporten skal rettes til deflaterede tal.** Linje 144 (eksemplet) siger "risen by almost 39 %". Det er den nominelle stigning (+38.8 %, Region Hovedstaden, ejerlejligheder, 2022Q1 til 2026Q2). I faste 2026Q2 priser er stigningen +23.5 %. Ret teksten til "almost 24 %" eller "about 23.5 % in real terms", og skriv at priserne er deflateret med forbrugerprisindekset. Tjek også Figure 1 og billedtekst, hvis de viser tallet
- [ ] **Tilføj kilde i `references.bib`:** Danmarks Statistik, Forbrugerprisindeks (PRIS01, 2025=100), hentet 19. december 2026. Beskriv metoden i Data-afsnittet: kvartalsgennemsnit af månedsindekset, priser omregnet til 2026Q2 priser. Nævn, at kortet (gennemsnit af de seneste 4 kvartaler, 2025Q3 til 2026Q2) stadig er nominelt, fordi det er et øjebliksbillede uden tidsudvikling

## Dashboard, mere polering (fra pensum)

- [ ] **Tjek dashboardet på de andres maskiner** (`python samlet.py`, `localhost:8050`). Oscar har kørt det på sin egen og x-aksen ser fin ud. Jeg har testet i en headless Chrome med Dash 4.5.2 og med Dash 2.9.0 (Plotly 5.15.0), men ikke på de andres computere
- [ ] **Tag nye screenshots og tjek Figure 1** i rapporten. Dashboardet ser anderledes ud nu (engelsk, åbent linjediagram, ingen boligtype-vælger i kortet, billedtekster). Tjek også billedteksten, der beskriver kontrollerne (a) til (e), og evalueringsafsnittets beskrivelse af vælgerne
- [ ] **Equal-area:** kortet bruger Web Mercator, og forelæsning 9 siger helst equal-area. Skriv det som begrænsning i rapporten (Danmark er lille, så forvrængningen er minimal)
- [ ] **Kortet er nominelt:** skriv i rapporten, at gennemsnittet af de seneste 4 kvartaler ikke er deflateret, fordi det er et øjebliksbillede

## Valgfrit

- [ ] **Mobilvisning (smal skærm, 390 px).** På computer er alt fint. På telefon er kortet klippet i venstre side (Jylland skåret af, fordi zoom i `udsnit()` regner med 560 px bredde), farveskalaen fylder meget, og linjediagrammets titel er klippet af. Kun relevant hvis nogen åbner dashboardet på telefon (brugertest eller QR-kode på posteren)
- [ ] **Rigtig brugertest** med 3 til 5 personer. Evalueringen er kun en heuristisk gennemgang lavet af forfatterne
- [ ] **Dashboard, kode:** tooltips/forklaring af "realiseret handelspris" og "boliger til salg"
- [ ] **Dashboard, kode:** ens regionsnavne på begge sider ("Hele landet" og "København og omegn" findes kun til højre)
- [ ] **Dashboard, kode:** loading-indikator på kortet
- [ ] **Dashboard, kode:** gem valgt filter i URL (`dcc.Location`)
- [ ] **Låneberegner:** rente, gebyrer og månedlig ydelse. Kræver kilde til rente, tal for gebyrer og et løbetids-input. Nævnt i Future Work


## Repo, oprydning (boligprojekt)

- ✅ `.gitignore` i repoets rod med `__pycache__/`, og `.pyc`-filerne er fjernet fra git (commit 700b073 på `natarbejde`)
- [ ] Overvej at tilføje `.claude/settings.local.json` til `.gitignore`
- [ ] `visualisering_rapport/paper.tex.orig` ligger i repoet (backup-fil). Slet den, hvis den ikke skal med
- [ ] Den lokale branch `natarbejde` er flettet ind i `main` og kan slettes
- ✅ `README.md` oprettet i `boligprojekt` (på engelsk): kørsel, filtabel, opdatering af data. **Skal tjekkes af jer:** trinene til de manuelle eksporter (`Lejlighed(1).csv`, `parcel_rækkehus.csv`, `udbud010.csv`) er skrevet ud fra filernes indhold og koden, ikke ud fra at klikke i Finans Danmarks statistikbank. Ret dem, hvis menuerne er anderledes. Skal committes
- ✅ `requirements.txt` oprettet i `boligprojekt` (dash, plotly, pandas, requests, med minimumsversioner, ikke låst). Dashboardet er testet med de laveste versioner. Skal committes. Installér med `pip install -r requirements.txt`
- [ ] **Libraries:** jeg har ikke fundet regler om tilladte libraries i kursusmaterialet (slides nævner kun Dash og Plotly). Tjek opgavebeskrivelsen på Itslearning eller spørg underviseren. Dashboardet bruger dash, plotly, pandas og standardbiblioteket, og hentescriptet bruger også requests
- [ ] `app.py`, `boligpriser_dashboard.ipynb`, `fetch_ejen77.py`, `ejen77.csv` er den gamle DST-prototype (landsdele, rød/grøn farve mod regel 6). Flyt til `arkiv/` eller slet
- [ ] `begynde projekt.ipynb` er 9 MB og ligger i git-historikken flere gange. Ryd output eller fjern fra repoet
- [ ] Omdøb `Lejlighed(1).csv` og `parcel_rækkehus.csv` til noget uden parentes og æ (kræver ret i `boligoverblik.py` og i filtabellen i `README.md`)
- ✅ Forældede kommentarer i `dashboard.py` rettet (ingen henvisning til `hoejre_side.py` og `app.py`, gældsfaktoren henviser til Finanstilsynet)
- [ ] Poster til postersessionen: ikke fundet i repoet

## Løst (fra branch `natarbejde`)

- ✅ **Tydelig tekst under nøgletalskortene (19. december):** teksten skifter mellem "▼ Show the trend" og "▲ Hide the trend", afhængigt af om diagrammet er åbent. Testet med alle klik i headless Chrome. Ændring i `boligoverblik.py`, endnu ikke committet
- ✅ **Pænere x-akse i linjediagrammet (19. december):** viser kun årstal (2022, 2023 og så videre) ved hver Q1, vandret i stedet for skråt, med titlen "Year (one point per quarter)". Hover viser stadig hele kvartalet (fx 2025Q3). Ændring i `boligoverblik.py`, testet i headless Chrome, endnu ikke committet
- ✅ **Polering fra pensum (19. december):** gitterlinjer i linjediagrammet er lys grå (Tufte, "mute the grid"). Linjediagrammet er åbent fra start (overview first). Kommuner uden data har mørk grå kant, så de kan ses i sort/hvid. Én fælles boligtype-vælger i venstre side styrer begge paneler, og regionvalget i venstre side zoomer også kortet (kortet har stadig sin egen regionvælger med "Whole country" og "Copenhagen and surroundings"). Billedtekst under linjediagrammet og under kortet. Linjediagrammets titel er kortere. Kortets tekst siger nu, at priserne er nominelle
- ✅ **Merge `natarbejde` til `main`** (fast-forward, 19. december). Rapporten, oversættelsen og oprydningen ligger nu på `main`
- ✅ **Deflatering (kursets regel 3):** linjediagrammet og nøgletalskortet "Sales price per m²" i venstre panel viser nu faste 2026Q2 priser, og ændringen er "Real change since 2022Q1". Indeks: Danmarks Statistik PRIS01 (2025=100), kvartalsgennemsnit i `boligprojekt/cpi_kvartal.csv`. Tjekket: 2025 gennemsnit er præcis 100,0, og tal for 2016 og 2017 stemmer med DST's egen side. Resultat for ejerlejligheder: Hovedstaden +23.5 %, Sjælland +11.2 %, Midtjylland +0.9 %, Syddanmark -5.2 %, Nordjylland -7.9 %. Parcel-/rækkehuse: Hovedstaden +9.6 %, Sjælland +1.9 %, Midtjylland -1.6 %, Syddanmark -2.0 %, Nordjylland -4.3 %
- ✅ **Zoom og træk slået fra** i linjediagrammet i `boligoverblik.py`
- ✅ **Dashboardet oversat til britisk engelsk** (`samlet.py`, `boligoverblik.py`, `dashboard.py`): alle labels, hover, statuslinjer, titler, fejlbeskeder, kommentarer og docstrings. Beløb vises som "DKK 2,600,000", procent som "+38.8%", kvartaler som "2026Q2" (som i rapporten). Boligtyper vises som "Owner-occupied flats" og "Detached and terraced houses". "Hele landet" hedder "Whole country" og "København og omegn" hedder "Copenhagen and surroundings". Regions- og kommunenavne er stadig de danske originaler. Variabelnavne i koden er stadig danske. Testet med alle regioner, boligtyper og klik på kortene
- ✅ **Tal-felt til m²** ved siden af slideren i `dashboard.py` (Enter i feltet flytter slideren, værdi holdes mellem 40 og 200). Accessibility-afsnittet i rapporten passer nu til koden. Testet i headless Chrome (værdier uden for 40 til 200 bliver rettet), ikke på de andres maskiner
- ✅ **Forklaring til grå kommuner** som signaturlinje under kortet ("Grå: ingen handler i de seneste 4 kvartaler", plus orange kant for budget)
- ✅ DKK 500.000 udbud mod salgspris: fjernet, ingen udbudspriser i data
- ✅ Perioder og boligtyper matcher datafilerne (2022K1 til 2026K2, 2025K3 til 2026K2 for kommuner)
- ✅ 39 % stigning i Hovedstaden: bekræftet som nominel tal (45.092 til 62.583 kr./m², +38,8 %). Reelt er den +23,5 %, se Deflatering
- ✅ Brønshøj mod centrum: rettet til ca. DKK 30.000 (postnr. 1000 mod 2700, ejerlejligheder, 2026K2)
- ✅ Gældsfaktor 4: kilde er Finanstilsynets vejledende udtalelse om § 21, stk. 4 (`finanstilsynet2025`)
- ✅ Alle `\cite`-nøgler findes i `references.bib`
- ✅ Akademiske referencer: Li et al. 2018 (HomeSeeker) og Rudolph et al. 2009 (FinVis)
- ✅ Evalueringssektion: heuristisk evaluering efter Nielsens 10 heuristikker
- ✅ Forklaring af begreber: Terminology-afsnit i rapporten
- ✅ Målgruppe indsnævret til førstegangskøbere
- ✅ Kilde-URL'er til Nordea, Danske Bank og Boligsiden opdateret
