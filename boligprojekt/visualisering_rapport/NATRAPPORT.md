# Natrapport

Skrevet under natarbejde på branch `natarbejde`. En tidligere session havde oprettet branchen og
`paper.tex.orig`, men ikke lavet nogen commits eller ændringer i `paper.tex` endnu. Alt arbejde
nedenfor er derfor lavet fra bunden i denne session.

## Status, opgave for opgave

| # | Opgave | Status |
|---|---|---|
| A1 | DKK 500.000, udbudspris vs. salgspris | Fjernet. Ingen datafil i repoet indeholder udbudspriser (kun realiserede priser i BM010 og antal til salg i UDB010). Sætningen er omformuleret uden tal, se "Ikke verificerbart" nedenfor |
| A2 | Perioder og boligtyper matcher datafiler | Tjekket og bekræftet. `boligoverblik.py` bruger 2022K1–2026K2 fra `parcel_rækkehus.csv`/`Lejlighed(1).csv`, `dashboard.py` bruger gennemsnit af 2025K3–2026K2 fra `priser_kommuner.csv`. Begge matcher teksten. `\todo` fjernet |
| A3 | 39 % stigning i Hovedstaden | Bekræftet: Ejerlejlighed, Region Hovedstaden, 2022K1 (45.092 kr./m²) til 2026K2 (62.583 kr./m²) = +38,8 %. Teksten "almost 39 %" er korrekt |
| A4 | DKK 40.000, Brønshøj vs. centrum | Rettet til ca. DKK 30.000, baseret på faktiske tal. Se "Standardvalg" punkt om Brønshøj nedenfor |
| A5 | Gældsfaktor 4, kilde | Fundet i `Kilder til boligprojektet.docx`: Finanstilsynets "Vejledende udtalelse om § 21, stk. 4" dokumenterer at en gældsfaktor over 4 som udgangspunkt regnes som høj. Tilføjet som `\cite{finanstilsynet2025}` |
| A6 | Alle `\cite`-nøgler findes i `references.bib` | Tjekket med grep efter hver ændring. Alle nøgler matcher |
| A7 | Sidetal 3–6 | Kunne ikke kompileres, se "Ikke verificerbart" |
| B8 | 1–3 akademiske referencer til Related Work | Tilføjet to: Li et al. 2018 (HomeSeeker) og Rudolph et al. 2009 (FinVis), begge verificeret via websøgning med forfattere, år, venue og DOI |
| B9 | Heuristisk evaluering (Nielsens 10 heuristikker) | Ny sektion "Evaluation" tilføjet. Baseret på faktisk gennemlæsning af `boligoverblik.py`, `dashboard.py` og `samlet.py`. Ingen testbrugere opfundet; sektionen siger eksplicit at det er en gennemgang af forfatterne, ikke en brugertest |
| B10 | Forklaring af begreber i interfacet | Afsnit "Terminology" tilføjet i rapporten (forklarer "realised sales price" og "homes for sale" i prosa). Selve dashboardets UI er ikke ændret, forslag til tooltips er noteret nedenfor |
| B11 | Konklusion som udkast | Allerede til stede og baseret på det faktiske indhold. `\todo` omformuleret uden tankestreg, markeret som udkast |
| C12 | Titel | Beholdt nuværende titel. Se "Standardvalg" |
| C13 | Målgruppe | Indsnævret til udelukkende førstegangskøbere, se "Standardvalg" |
| C14 | Låneberegner | Uændret i koden. Krav til at tilføje rente/gebyrer/ydelse beskrevet nedenfor |
| C15 | Forfatternavne | Uændret: to "Firstname Lastname" som TODO, Emil Mølgaard Hansen beholdt (stod allerede i `paper.tex`) |
| C16 | Acknowledgements | Udkommenteret med `%`. Bruger skal vælge vejleder eller slette sektionen |

## Det brugeren selv skal gøre

- **Titel:** Vælg mellem den nuværende titel og de to alternativer i "Standardvalg" nedenfor, eller find på en bedre
- **Forfatternavne:** Udfyld de to "Firstname Lastname" i `\author{...}` med rigtige navne
- **Vejleder/Acknowledgements:** Sektionen er udkommenteret nederst i `paper.tex`. Fjern `%` og skriv en tak, eller slet sektionen helt
- **Evt. rigtig brugertest:** Hvis I vil gå videre end den heuristiske gennemgang i rapporten, mangler der en brugertest med 3–5 rigtige testpersoner (trin 8 i pensum). Jeg har ikke opfundet nogen testbrugere eller resultater
- **Kompilering:** Jeg havde ikke LaTeX installeret i denne session (`pdflatex`/`latexmk` findes ikke), så sidetallet (krav: 3–6 sider) er ikke verificeret. Kompilér selv og tjek, især fordi jeg har tilføjet en hel ny sektion ("Evaluation")
- **Dashboard-forslag (kodeændringer, ikke lavet af mig):**
  - Tilføj korte forklaringer/tooltips til begreber som "realiseret handelspris" og "boliger til salg" direkte i UI'en, fx som en lille (i)-ikon med hover-tekst ved siden af hvert nøgletal, eller en linje under hver dropdown
  - Lav landsdækkende regionsnavne konsistente mellem `boligoverblik.py` (de 5 officielle regioner) og `dashboard.py` (som også har "Hele landet" og en specialgruppering "København og omegn"). Enten tilføj "Hele landet" og "København og omegn" til venstre side, eller fjern specialgrupperingen til højre
  - Overvej at vise en loading-indikator ved langsomme opdateringer af kortet
  - Overvej at lægge den valgte region/boligtype i URL'en (`dcc.Location`), så et bestemt filter kan deles eller bogmærkes

## Låneberegner: hvad kræver rente, gebyrer og månedlig ydelse

Opgave C14 beder om en beskrivelse her i stedet for en kodeændring:

- **Rente:** Kræver en kilde til en aktuel referencerente (fx Nationalbankens rentestatistik eller en bestemt banks udbudte rente) og en beslutning om fast eller variabel rente skal bruges som eksempel
- **Gebyrer:** Kræver tal for typiske engangsomkostninger ved boligkøb (tinglysningsafgift, advokat, evt. ejerskifteforsikring). Tinglysningsafgiften er lovreguleret og kan beregnes eksakt; de øvrige er skøn, der bør have en kilde
- **Månedlig ydelse:** Kræver en annuitetsformel baseret på lånets størrelse, rente og løbetid. Løbetiden er ikke valgt noget sted i den nuværende beregner og skal tilføjes som input
- Alt dette er allerede nævnt i rapportens "Future Work", og kræver ændringer i `dashboard.py` (`maks_koebspris`-funktionen og layoutet), som jeg ikke har rettet, da jeg kun må læse kodemappen

## Standardvalg

- **Titel:** Beholdt "A Housing Market Dashboard for First-Time Buyers in Denmark". Alternativer, hvis gruppen vil skifte:
  1. "Can I Afford It? A Dashboard Connecting Danish Housing Prices to Personal Finances"
  2. "From Market Overview to Budget: An Interactive Dashboard for the Danish Housing Market"
- **Målgruppe:** Indsnævret til udelukkende førstegangskøbere. Begrundelse: `Keypoints fra visualisering til opgaven.docx` definerer eksplicit brugeren som "førstegangskøber", og låneberegneren/kortets budgetfilter giver kun mening for en bruger der endnu ikke har købt bolig og har brug for et første skøn. Sætningen om sekundære brugere (flyttere, offentligheden) er fjernet fra "Target users", da den ikke er dokumenteret som et designmål
- **Brønshøj vs. centrum:** Beregnet selv ud fra `priser_postnumre.csv` (postnummer 1000 vs. 2700), som ligger i repoet men ikke bruges i det nuværende kort (kortet bruger kun `priser_kommuner.csv` på kommuneniveau). For ejerlejligheder var forskellen i seneste kvartal (2026K2) 86.598 − 55.851 = 30.747 kr./m², afrundet til "around DKK 30,000" i teksten. Forskellen varierer fra ca. 10.600 til 34.500 kr./m² afhængigt af kvartal og boligtype; jeg valgte seneste kvartal og ejerlejligheder, da det er den mest aktuelle og mest sammenlignelige kategori (begge postnumre har ejerlejlighedsdata i alle kvartaler, parcel-/rækkehus mangler data for 2700 i flere kvartaler)
- **Acknowledgements:** Udkommenteret med `%` fremfor slettet, så gruppen nemt kan aktivere den igen
- **Gældsfaktor-kilde:** Brugte Finanstilsynets "Vejledende udtalelse om § 21, stk. 4" som primær kilde, da den direkte dokumenterer at gældsfaktor > 4 regnes som høj. Overvejede også Nationalbankens analyse om "låneregler i lyset af højere renter" (2024) og Erhvervsministeriets baggrundsnotat, begge fundet i `Kilder til boligprojektet.docx`, men brugte kun én kilde for ikke at overbelæsse en enkelt sætning. Begge er stadig gode kandidater, hvis gruppen vil uddybe afsnittet
- **Nordea/Danske Bank/Boligsiden-URL'er:** Opdateret til konkrete, verificerede sider (fundet via websøgning), i stedet for de tidligere TODO-placeholders

## Ting jeg ikke kunne verificere

- **DKK 500.000 i forskel mellem udbudspris og salgspris:** Ingen fil i `boligprojekt`-mappen indeholder udbudspriser (kun realiserede priser og antal udbudte boliger). Sætningen er omformuleret til at sige at vi ikke kan tallet selv ud fra vores data, med en henvisning til Boligsiden som mulig ekstern kilde, uden selv at opfinde et tal
- **Sidetal (3–6 sider):** Kunne ikke kompilere `paper.tex` i denne session (intet LaTeX-værktøj fundet: `pdflatex`, `xelatex`, `latexmk` findes ikke i miljøet). Rapporten er nu 164 linjer kildetekst mod oprindeligt 152, og der er tilføjet en hel ny sektion ("Evaluation" med 10 punkter). Dette **skal** tjekkes af gruppen efter kompilering; hvis den nye sektion gør rapporten for lang, er "Evaluation"-listen det nemmeste sted at forkorte
- **Nordea/Danske Bank boliglånsberegnernes nøjagtige nuværende indhold:** Jeg har bekræftet at siderne eksisterer (via websøgning), men har ikke selv åbnet dem i en browser for at se deres aktuelle indhold i detaljer
- **EG.bbx, dfadobe.sty og de øvrige LaTeX-skabelonfiler:** Ikke rørt, antaget korrekte som en del af EuroVis-skabelonen

## Noter til B10 (forklaring af begreber)

Jeg har tilføjet et "Terminology"-afsnit i selve rapportteksten (i Visual Design-sektionen), som forklarer
"realised sales price" og "homes for sale" i prosa. Det opfylder opgavens krav om korte forklaringer i
rapporten. Ændringer i selve dashboardets UI (tooltips, infoikoner) er kun foreslået ovenfor under
"Det brugeren selv skal gøre", ikke implementeret, da jeg ikke må ændre filer i kodemappen.
