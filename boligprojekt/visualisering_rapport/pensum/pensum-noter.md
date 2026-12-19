# Pensum-noter: Visualization (DM878 / DS808, SDU)

Underviser: Stefan Jänicke. Øvelser: Rheannon Lefever.
Kilde: kursusoversigten og forelæsning 01 til 06 og 08 til 12. **Forelæsning 07 mangler** i materialet.
Nogle slides er billeder uden tekst (fx dele af 06, 08, 09, 10, 11, 12). Det der står her er kun det der kunne læses som tekst.

Brug filen først. Åbn de enkelte pdf'er kun hvis noget skal tjekkes i detaljer.

---

## 1. Eksamen og projekt (kursusoversigten)

* Aflevering: kort projektrapport (ca. 3 til 6 sider), visualiseringsprojekt (dashboard i Dash og Plotly) og poster-session
* Mål: paper eller poster der kunne accepteres på EuroVis 2026
* Grupper: op til 4 personer
* Otte trin i projektet:
  1. Vælg emne
  2. Find problemet / forskningsspørgsmålet
  3. Vælg og skaf datasæt
  4. Analysér og rens data
  5. Formulér en visualiseringsløsning (hypotese)
  6. Brugercentreret design
  7. Lav dashboard i Dash og Plotly
  8. **Evaluér løsningen**

### Hvad hvert trin kræver

* **Problem:** definér kerneproblemet, forstå brugernes smerter, find huller i data, byg på forskning, formulér hypoteser
* **Data:** definér krav, brug troværdige kilder (Kaggle, Google Dataset Search, dst.dk), vurdér kvalitet, tænk på dataetik, forbehandl
* **Rensning:** udforsk, håndtér manglende værdier, find outliers, transformér og lav afledte variabler
* **Design:** match visualiseringstype til data og mål, valider antagelser med grafik, fremhæv mønstre og fjern støj
* **Brugerfokus:** forstå brugerens mål og forventninger, test let at fortolke og navigere, indsaml feedback, iterér
* **Dashboard:** lav mockups på papir eller slides først, brug HTML og CSS, callbacks til interaktion, ensartet styling, test og debug
* **Evaluering:** mål mod projektets mål, effektivitet, dataens korrekthed, brugbarhed og brugeroplevelse, sammenlign med andre løsninger, indarbejd feedback

---

## 2. Forelæsning 01: Introduktion

* Informationsoverload: data vokser hurtigere end vi kan læse
* Information visualization (Card, Mackinlay, Shneiderman 1999): computerstøttede, interaktive, visuelle repræsentationer af **abstrakte data** der forstærker kognition
* Abstrakte data har ingen indbygget rumlig struktur (modsat scientific visualization som CT-scanninger)
* Hjernen behandler visuelle træk (farve, form) hurtigere end tekst og tal (preattentive processing). Visualisering er ekstern hukommelse
* **Visual data analysis vs. data mining**
  * Data mining: når man kender data godt og ved hvad man leder efter
  * Visual data analysis: når man ikke ved hvordan opgaven skal gribes an, kender lidt til mønstre, skal verificere en algoritme, har brugere uden tekniske evner, eller vil lave udforskende analyse
  * Eksempel: Anscombes kvartet (samme statistik, helt forskellige plots)
* Visualisering bruges til både **udforskning** og **kommunikation**
* Tænk i opgaver: hvilke spørgsmål hjælper en visualisering med at besvare?

---

## 3. Forelæsning 02: Infografik og designregler

Pionerer: Minard (Napoleons felttog), John Snow (kolerakort 1854), Playfair (første søjlediagram), Tufte.
Challenger-katastrofen: dårlige diagrammer (manglende forklaring, chartjunk, forkert rækkefølge) skjulte det vigtigste, nemlig temperatur.

### Tuftes principper

* **Graphical excellence:** vis data, få seeren til at tænke på indholdet, forvræng ikke, mange tal på lidt plads, understøt sammenligning, vis flere detaljeniveauer fra overblik til detalje, tjen et klart formål
* **Graphical integrity:** visualiseringer skal fortælle sandheden
  * **Lie factor** = ændring vist i grafikken / ændring i data. Mål er mellem 0,95 og 1,05
  * Vis skalaer og vis datavariation, ikke designvariation
  * **Tidsserier med penge: brug deflaterede, standardiserede enheder, ikke nominelle**
  * Antal informationsbærende dimensioner må ikke overstige datas dimensioner
  * Søjler skal have nul-baseline
* **Data-ink ratio:** mest muligt af blækket skal vise data. Redundans kan dog hjælpe
* **Chartjunk:** elementer der ikke hjælper forståelsen. Undgå mønstre og teksturer (moire-effekt). Gør gitteret svagt ("mute the grid")
* Small multiples er et godt greb

### Opsummerede retningslinjer

1. Vælg det rigtige format (tabel, figur eller tekst). En simpel tabel er ofte nok
2. Fortæl en historie med data
3. Gør figuren læservenlig: forklar i billedtekst, stav ord ud, y-akse-label læsbar
4. Håndtér farver med omtanke: ingen mønsterfyld, tjek at det virker i sort/hvid
5. Undgå unødvendig kompleksitet
6. Professionelt udtryk: skriftstørrelse, akseintervaller, legend må ikke dække data
7. Principperne er ikke love. Brug dømmekraft. **Above all else show the data**

Modsat holdning: Bateman et al. 2010 viser at udsmykning kan hjælpe hukommelsen. Dieter Rams: god design er langtidsholdbar.
Begrænsning: statiske infografikker viser kun det designeren har udtrukket på forhånd. Interaktiv visualisering gør mere.

---

## 4. Forelæsning 03: Designmodeller

* **Information Visualization Reference Model (Card 1999):** raw data → (data transformations) → data tables → (visual mappings) → visual structures → (view transformations) → views. Starter med en opgave
* **Visual analytics** (Keim et al. 2008): kombinerer automatisk analyse og interaktiv visualisering
* **Cycle of Encoding and Decoding:**
  * Designer (encoding): identificér objekter, definér datastruktur og indsaml data, lav visualisering
  * Bruger (decoding): knæk "oversættelsesnøglen" (hvad betyder punkter, farver, legends), fortolk, opdatér mental model
  * Designeren skal sikre at publikum har den viden der skal til for at afkode
* **Mental model:** brugere forventer ting. Visualiseringer der strider mod forventningen forvirrer
* **Munzners nested model:** fire niveauer (domæne, data/opgave-abstraktion, encoding/interaktion, algoritme). Fejl øverst smitter nedad (upstream/downstream threats)
* **Participatory visualization design:** bruger, opgave, data, visualisering, interaktion, udvikler og **feedback-loops**
  * Tre trin: **data abstraction, task abstraction, visual encoding / interaction idiom**
* Don Norman: observér, test, iterér, lær

---

## 5. Forelæsning 04: Data abstraction ("What")

* **Datatyper:** items (entiteter), attributter, relationer, spatiale data (positioner), felter (kontinuerlig sampling)
* **Datasættyper:** 2D-tabeller, nD-tabeller, netværk, træer, felter, geometri, andre (sæt, lister, klynger)
* **Tilgængelighed:** statisk eller dynamisk (streams gør design sværere)
* **Attributtyper:**
  * Kategoriske (ingen orden, fx genre)
  * Ordinale (orden uden aritmetik, fx tøjstørrelse)
  * Kvantitative (aritmetisk sammenlignelige, fx pris)
  * Hierarkiske (fx postnumre, tid)
* **Ordningsretning:** sekventiel (fast min eller max), divergerende (nulpunkt, fx højde over havet), cyklisk (fx årstider)
* Data semantics: datatype fortæller computeren, semantik fortæller os hvad værdien betyder

---

## 6. Forelæsning 05: Task abstraction ("Why")

* Actions er verber, targets er navneord
* **Actions (høj niveau):** discover, present, enjoy, annotate, record, derive
* **Search (mellem niveau):** lookup (kendt element, kendt sted), locate (kendt element, ukendt sted), browse (ukendt element, kendt sted), explore (ukendt, ukendt, start med overblik)
* **Query (lavt niveau):** identify, compare, summarize
* **Targets:**
  * Højt niveau: mønstre og outliers, features
  * Lavt niveau (multivariate): find værdi, ekstremer, fordeling, afhængigheder, korrelation, similaritet
  * Netværk: struktur, stier. Geometri: sammenlign former
* Vigtigst: **trends, outliers, distributions, correlations**
* Mål: oversæt domænespecifikke opgaver til generiske opgaver en visualisering kan hjælpe med

---

## 7. Forelæsning 06: Visual encoding og interaktion ("How")

* **Marks** (punkt, linje, areal) og **channels** (position, længde, farve, størrelse, form osv.)
  * Identity channels: hvad og hvor (kategorier)
  * Magnitude channels: hvor meget (kvantitativt)
  * Brug den mest effektive channel til det vigtigste
* **Kriterier for channels:** accuracy, discriminability, separability vs. integrality, popout, relative vs. absolute vurdering (Webers lov, brug fælles skala), grouping
* **Gestalt-love:** proximity, similarity, closure, continuity, good form, symmetry, common region, connectedness
* **Arrange:** tabeller (scatter, søjle, linje, heatmap), rumlige data (choropleth, bubble, glyph maps), netværk
* **Rules of thumb:**
  * Ingen uberettiget 3D (skjuler data, forvrider)
  * Ingen uberettiget 2D (er 1D nok? lister er gode til lookup)
  * **Eyes beat memory:** to synlige views er bedre end at huske. Giv overblik. Pas på change blindness
  * **Visual Information Seeking Mantra:** overview first, zoom and filter, details on demand
  * Responsivitet er et krav. Ingen interaktion hvis det ikke er nødvendigt
  * **Get it right in black and white:** vigtig info skal kunne ses i luminans eller form
  * **Function first, form next**
* Problem-driven vs. technique-driven udvikling. Projektet her er problem-driven: start med domænespørgsmål, abstraher data og opgaver

---

## 8. Forelæsning 08: Numeriske data og diagrammer

* Opgaver: find anomalier, klynger, korrelationer, sammenlign trends, opsummér fordeling
* **Univariate:**
  * Søjlediagram: bedst til at sammenligne enkeltværdier. **Skal have 0-baseline**
  * Histogram: fordeling, skævhed og modalitet
  * Boxplot: median, kvartiler, outliers, spredning
  * Liniediagram: trends over tid, kontinuerte data. Antyder at huller kan interpoleres
  * Cirkeldiagram: del af helhed. Brugt i erhverv, sjældent i forskning
* **Bivariate:** scatterplot (korrelation, outliers)
* **Multivariate:** bubble chart (størrelse og farve som ekstra variable), scatterplot matrix (n*n korrelationer, kan være overvældende), parallel coordinates (rækkefølge af akser betyder noget, virker bedst interaktivt), starplot
* Valget afhænger af data og opgave

---

## 9. Forelæsning 09: Geospatiale data og kort

* Geovisualisering: udforskning, analyse, syntese og præsentation af rumlige data
* **Projektioner:** equal-area (areal bevares), conformal (vinkler), equidistant (afstande). Mercator, Gall-Peters, Lambert conformal conic, Robinson, Eckert IV
* **Choropleth bør bruge equal-area-kort**
* **Dataformater:** raster (celler, kontinuerlige data) vs. vector (punkter, linjer, polygoner, præcise). GIS stabler lag
* **Entiteter:** punkt, linje, polygon, med numeriske eller kategoriske attributter
* **Korttyper:**
  * **Choropleth:** polygoner farvet efter værdi. Farveskala afhænger af emnet
  * Glyph maps: symbol pr. datapunkt, størrelse og farve. Begrænset antal punkter
  * Heat maps: mange datapunkter, aggregeret farve
  * Contour maps: isolinjer
* Typiske opgaver: sammenlign værdier mellem steder, udforsk fordeling, tjek nærhed, relatér værdi, position og form

---

## 10. Forelæsning 10: Tidsdata og tidslinjer

* Tidsskala: ordinal, diskret, kontinuert
* Gyldighed: punktbaseret (tidsstempler) vs. intervalbaseret
* Arrangement: lineær vs. cyklisk
* Dimensionalitet: én vs. flere attributter
* **Space-time cube** og operationer (Bach et al. 2014): time cutting, time flattening (inkl. farvet), time juxtaposing, space flattening, space cutting, sampling
* Små multiples og spiraler er mulige. Stacked graphs, horizon graphs
* Usikker tid kan visualiseres (fx "omkring 1630")
* Typiske opgaver: lookup, identify, compare. Targets: trends, korrelationer, fordelinger, outliers

---

## 11. Forelæsning 11: Relationelle data og grafer

* Graf G = (V, E). Noder (entiteter) og kanter (relationer). Grad, stier, cykler, sammenhængende komponenter, vægtede og rettede grafer, træer
* **Opgaver (Lee et al. 2006):** topologi (adjacency, accessibility, common connection, connectivity), attributbaserede, browsing (følg sti, revisit), overblik
* **Layouts:** force-directed, barycenter, circular (chord), arc diagrams, trælayout (Reingold-Tilford, radial)
* **Æstetiske kriterier:** minimér krydsninger, areal og knæk, maksimér mindste vinkel og symmetri

---

## 12. Forelæsning 12: Tekstvisualisering

* Korpus = tekstsamling. Tekst har niveauer: samling, tekst, afsnit, sætning, ord
* **Teknikker:** tekstvisninger (tekst forbliver læsbar med annotationer), tag clouds (skriftstørrelse efter frekvens), heat maps (struktur), netværk (ord, dokumenter)
* Eksempler: Word Tree, Phrase Nets, TagPies, TagSpheres
* Typiske opgaver: summarize, browse, explore, compare

---

## 13. Hvad der er særligt vigtigt for boligdashboardet

Alt herunder er fortolkning af slides. Der er ingen eksplicitte bedømmelseskriterier i materialet.

* **Evaluering er det sidste projekttrin** og mangler stadig i rapporten. Fx 3 til 5 testbrugere eller heuristisk gennemgang
* **Brug deflaterede priser** i tidsserier over boligpriser (Tufte)
* **Søjler har 0-baseline.** Linjer må have afskåret akse, men vis det tydeligt
* **Choropleth:** equal-area-kort, én farve fra lys til mørk (luminans), ikke rød og grøn, ikke regnbue
* **Farver:** kategoriske max 6 til 12, tjek at det virker i sort/hvid
* **Abstraher data og opgaver tydeligt i rapporten:** hvilke attributter (kvantitative, kategoriske, geografiske, tid), hvilke actions og targets (fx compare priser mellem kommuner, identify hvor man har råd, explore tidsudvikling)
* **Overview first, zoom and filter, details on demand:** landskort, zoom på København, klik for tidsserie
* **Lie factor** tæt på 1. Ingen 3D, ingen chartjunk
* **Forklar begreber i interfacet** (fx "realised sales price"), brug læsbare akse-labels og billedtekster
* **Interaktion kun hvis nødvendig.** Hold responstiden lav
* **Function first, form next**
* **Brugercentreret:** definér målgruppe og opgaver før diagramtype, iterér med feedback
* **Transparens om datagrænser** (fx databrud i EJEN77, manglende celler i landdistrikter)
