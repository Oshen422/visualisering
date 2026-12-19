# Rapportarbejde: boligdashboard (EuroVis short paper)

Du arbejder på en kopi af en Overleaf rapport. Dashboardets kode og data ligger i mappen over denne, og den skal du kun læse. Du må aldrig ændre noget uden for denne mappe.

## Mapper

- Arbejdsmappe (her må du skrive): `C:\Users\Oscar\githubrepo\visualisering\boligprojekt\visualisering_rapport`, med `paper.tex`, `references.bib`, `egpubl.cls`, `eurovis2024.sty` og `dashboardOverview.png`
- Kode og data (kun læsning): `C:\Users\Oscar\githubrepo\visualisering\boligprojekt`, altså mappen `..`. Ret, opret eller slet aldrig filer der
- Brug dem til at tjekke tal, perioder, boligtyper og hvordan dashboardet faktisk fungerer

## Arbejdsmåde

- Mappen ligger i et git repo. Opret en branch `natarbejde` og arbejd kun der. Commit kun filer i denne mappe. Lav også en sikkerhedskopi `paper.tex.orig` før du ændrer noget
- Lav små, adskilte ændringer, ét punkt ad gangen
- Skriv beslutninger, åbne spørgsmål og ting du ikke kunne verificere løbende i `NATRAPPORT.md`
- Stil ingen spørgsmål. Vælg det sikreste standardvalg og notér det
- Ingen push, ingen sletning af filer

## Skrivestil

- Engelsk i rapporten, simpelt og præcist
- Ingen tankestreger i teksten
- Behold `\todo{...}` kun hvor noget stadig kræver en menneskelig beslutning. Fjern den når punktet er løst

## Regler for indhold

- Opfind aldrig kilder, tal, citater, testbrugere eller testresultater
- Hvert tal i rapporten skal kunne spores til en datafil i repoet, dashboardkoden eller en kilde du selv har fundet og læst
- Akademiske referencer skal være rigtige papers fundet via søgning, med korrekt BibTeX
- Kan noget ikke verificeres: fjern eller omformulér det, og notér det i `NATRAPPORT.md`
- Alle `\cite` nøgler skal findes i `references.bib`
- Rapporten skal være 3 til 6 sider. Kompilér med `latexmk -pdf paper.tex` hvis det findes og tjek sidetallet

## Opgaver

A. Tjek mod data og kilder
1. DKK 500.000 forskel mellem udbudspris og salgspris: verificér, og skriv niveau og boligtype
2. Perioder og boligtyper i teksten skal matche datafilerne
3. 39 % stigning i Hovedstaden: tjek mod dashboardets data
4. DKK 40.000 forskel Brønshøj mod centrum: find kilde, ellers fjern sætningen
5. Gældsfaktor 4: find kilde hos Finanstilsynet, eller ret faktoren med kilde
6. Alle `\cite` nøgler findes i `references.bib`
7. Sidetal 3 til 6

B. Indhold
8. 1 til 3 rigtige akademiske referencer til Related Work, med BibTeX
9. Evaluering som heuristisk gennemgang efter Nielsens 10 heuristikker på det faktiske dashboard. Skriv tydeligt at det ikke er brugertest. Opfind ingen testbrugere
10. Korte forklaringer af begreber i interfacet, fx "realised sales price". Hvis det kræver ændringer i dashboardkoden: foreslå dem i `NATRAPPORT.md`, ret dem ikke
11. Konklusionen som udkast baseret på det der faktisk står i rapporten

C. Standardvalg (markér i `NATRAPPORT.md`)
12. Titel: vælg den bedste, og skriv 2 alternativer
13. Målgruppe: følg hvad dashboardet faktisk er bygget til
14. Låneberegner: uændret. Beskriv i `NATRAPPORT.md` hvad det kræver at tilføje rente, gebyrer og månedlig ydelse
15. Forfatternavne: lad "Firstname Lastname" stå som TODO, medmindre navne findes i repoet
16. Acknowledgements: udkommentér sektionen med `%` og notér at brugeren skal vælge vejleder eller slette den

## Afslutning

Skriv øverst i `NATRAPPORT.md`:
- Tabel over hvad der er gjort (punkt, status)
- Hvad brugeren selv skal gøre (titel, forfattere, vejleder, evt. rigtig brugertest)
- Ting du ikke kunne verificere
