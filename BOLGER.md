# Bølgelogg og overlevering

Arbeidet gjøres i bølger. Etter hver bølge rapporterer Claude i dette formatet:

1. Hva jeg (Claude) har gjort
2. Hva du må teste (bare det Claude ikke kan teste selv)
3. Vedlegg/filer du trenger
4. Spørsmål du må svare på (med svaralternativer og anbefalt svar)
5. Hva neste bølge bør være
6. Forslag til melding for neste bølge, klar til å kopiere inn i en ny chat

## Føringer fra eier

- Språk: norsk bokmål.
- Utforming: se «Utforming» i `README.md`. Ingen kort, skygger, gradienter eller pynt. Størrelse følger viktighet. Siden skal fungere som et verktøy, også når noe går galt (tomt søk, ugyldig felt, sperret lagring, mobil, tastatur, kontrast).
- Kontrollspørsmål for alt nytt: Hva skal brukeren gjøre her, og hvor godt fungerer det når noe går galt?
- Eksamen varer 4 timer. Siden publiseres med GitHub Pages fra `main`.

## Status

| Bølge | Innhold | Status |
|---|---|---|
| 1 | Uttrekk fra Drive (10 eksamener med LF, forelesninger kap. 1–11 og 13, kapittel-LF kap. 2–13) og eksamensanalyse | Ferdig |
| 2 | Regnemotor, 27 generatorer, prøveeksamen, eksamensdata, teori, quiz, formler, kalkulatorer | Ferdig |
| 3 | Ny utforming, feiltilstander, mobil, tilgjengelighet, nettlesertest (213 kontroller) | Ferdig |
| 4 | Faglig kvalitetssikring: teori, 148 quizspørsmål, 27 generatorer og 10 eksamenssett etterregnet mot `kilder/` | Ferdig |
| 5 | Fire generatorpunkter ryddet, tre nye generatorer, prøveeksamen på papir med fasit bakerst, flytting av fremdrift mellom enheter | Ferdig |
| 6 | Fire nye generatorer fra kapittel-LF (6.5, 6.9, 8.8, 8.12), repetisjonsliste, durasjonspunktet sjekket mot forlagets lysbilder | Ferdig |
| 7 | Tre nye generatorer fra kapittel-LF (6.1, 8.10, 8.9 med 8.1d), quiz med repetisjon | Ferdig |
| 8 | Fire nye generatorer fra kapittel-LF: kapittel 12 (12.1–12.2, 12.3, 12.5) og salg av driftsmiddel (8.3) | Ferdig |
| 9 | Factoring (7.7b, 7.8) og nøkkeltall for likviditet (12.3), dager i året gjort konsekvent | Ferdig |
| 10 | 14 nye quizspørsmål (factoring og nøkkeltall for likviditet), åpne punkter gjennomgått, installasjonskostnad lukket | Ferdig |
| 11 | 21 nye quizspørsmål (kontantrabatt, kredittpolitikk, Altmans Z, prisstigning), forklaringer i eldre spørsmål fullført, tall brytes ikke i quizen på mobil | Ferdig |
| 12 | 7 nye quizspørsmål i kapittel 1 (12 i alt), hardt mellomrom i tusenskillet på hele siden | Ferdig |
| 13 | Hardt mellomrom mellom tall og «%» og mellom tall og «kr» på hele siden | Ferdig |
| 14 | Hardt mellomrom mellom tall og «dager», «år», «tusen» og «prosentpoeng» på hele siden | Ferdig |
| 15 | Åpne punkter: factoring med kortere kredittid og durasjon lukket. Hardt mellomrom også før «prosent», «mill.», «millioner», «mnd.», «måneder» og «timer» | Ferdig |
| 16 | 16 nye quizspørsmål (fire i hvert av kapittel 2, 3, 5 og 6), alle feil tallalternativer i de fire kapitlene forklart | Ferdig |
| 17 | Alle feil tallalternativer forklart i alle 13 kapitler, fire nye quizspørsmål i kapittel 10 og 13 | Ferdig |
| 18 | Fire nye quizspørsmål i kapittel 8 og 11 | Ferdig |
| 19 | Prøveeksamenen på mobil: klokkeraden, hopp og fokus, levering med tomme felt, resultattabellen, Excel-formler i 320 px | Ferdig |
| 20 | Brede tabeller på mobil: snudde årstabeller, fast første kolonne, strek og hint når tabellen kan rulles | Ferdig |
| 21 | Fire nye quizspørsmål i kapittel 1 og 9. Alle kapitler har nå minst 16 | Ferdig |
| 22 | To nye generatorer fra kapittel-LF (4.13 modifisert internrente, 4.11 lisens eller egenproduksjon), fire nye quizspørsmål i kapittel 4, 6 og 8 | Ferdig |
| 23 | Fire nye quizspørsmål i kapittel 10 og 11 | Ferdig |
| 24 | Fire nye quizspørsmål i kapittel 3 og 7 | Ferdig |
| 25 | Excel-arbeidsbøker: eksamensoppgaver per kapittel, og fasit | Ferdig |
| 26 | Nyeste eksamen først i Excel, og nedlasting av Excel-filene fra siden | Ferdig |
| 27 | Kapittelmerke i Excel, pensum per deloppgave på siden, Øv-meny i prognosen, Kalkulatorer i menyen | Ferdig |
| 28 | Eksamensboka: Excel-fil med sju maler som regner, formelark og fasit, kontrollert mot 30 oppgaver | Ferdig |
| 29 | «Kjenn igjen oppgaven»: quiz med ordrett eksamenstekst, oppgavetype for hele oppgaver og grep for delspørsmål | Ferdig |
| 30 | Gjennomgang av «Kjenn igjen oppgaven» og eksamensboka: lenke rett til oppgaven, to feilsvar som kunne forsvares, feilverdier og advarsler i malene | Ferdig |
| 31 | «Feller i teksten»: 13 eksamenstekster der man merker opplysningene som ikke skal med i kontantstrømmen | Ferdig |

## Bølge 4: faglig kvalitetssikring (ferdig)

Alt innhold er lest linje for linje og etterregnet uavhengig av `js/fin.js`, mot `kilder/`.
Læreboka og originalfilene i Drive er ikke lest på nytt; kontrollen er mot uttrekkene.

Dekning:

- Teori kap. 1–13: alle formler, eksempler, tabeller og «typiske feil». Ingen gale formler eller eksempeltall. ARR-variantene samsvarer med kapittel-LF. Altman Z bruker 1968-koeffisientene (1,2 / 1,4 / 3,3 / 0,6 / 0,999) som kapittel-LF 12.5.
- Quiz: alle 148 spørsmål. Ingen gal `correct`. Én tvetydig formulering og to forklaringer rettet.
- Generatorer: alle 27, fasit etterregnet for 200–500 frø hver uten avvik. Feilene lå i løsningstekst, oppgavedata og kanttilfeller.
- Eksamener: alle 40 oppgaver, tekst og tabeller sammenlignet maskinelt med kilden, alle fasittall etterregnet.

Rettet:

- Eksamen mars 2017 oppg. 4d/4e: LF oppgir internrente 9,17 % på differanseinvesteringen. Etterregning gir 8,68 %. Siden viser begge.
- Eksamen 2023 4c og 2024 4c: fortegn på «NV av økt skatt» i løsningsmetoden. 2021 4b: formelen viste avrundet WACC som ikke ga LF-tallet. 2023 2f: tallfestet at serielån gir høyere effektiv rente (8,11 % mot 8,04 %), mot LFs første setning.
- Teori: nominell rente i «rentefri» avbetaling (0 %, ikke 14,55 %), skattesats 27 % i 2016 og mars 2017, eksamensfrekvens for renteregning og ekvivalent annuitet, enhet i payback-tabellen.
- Generatorer: løsning når vekst = rente (delte på null i teksten), mellomregning med avrundet månedsrente, «de første 1 året», giringskommentar som ikke passet tallene, begge prosjekter med negativ nåverdi, vedlikehold som kunne bli 0, oppgitt avkastning som ikke ga fasiten for alfa, aksjer med forventet avkastning under risikofri rente, deloppgave k merket «undefined», toleranse for minimum-varians-vekt, tusenskille i Excel-formler.

Åpne punkter fra bølge 4: de fire generatorpunktene er rettet i bølge 5. Resten står under «Åpne punkter» nederst.

Test etter bølgen: `node tools/check.js 300` OK, `tools/e2e.js` 213 bestått.

## Bølge 5: rydding, nye oppgavetyper, papir og flytting (ferdig)

Generatorpunktene fra bølge 4 (alle kontrollert over 3000 frø med uavhengig regning fra oppgaveteksten, 0 avvik):

- `k10-to-aksjer-tilstander`: trekker tilstandene på nytt til minimum-varians-vekten ligger mellom −50 % og 150 % (før: 5 % av frøene over 300 % eller under −200 %). Shortsalg-tilfellet finnes fortsatt.
- `k11-wacc-kvm`: markedsverdiene velges fra en totalverdi, så E/V er nøyaktig den oppgitte andelen.
- `k8-nv-etter-skatt-komplett`: |NNV| er alltid over 0,6 % av investeringen, så et svar med motsatt fortegn faller aldri innenfor toleransen (±0,4 %). Siden sier da «fortegnet er feil».
- `k5-payback-kapitalrasjonering`: beste udelelige kombinasjon er alltid entydig. Løsningen viser også nest beste kombinasjon og hva NVI-rangering gir (avviker fra optimum i ca. 27 % av frøene, et godt læringspoeng).

Nye generatorer (30 i alt), hver etterregnet over 1000 frø fra oppgaveteksten (21 000 tallsvar, 0 avvik), og regnefunksjonene kontrollert mot kildene (28 kontrolltall):

- `k2-hotell-differanse` (2022 oppg. 1): økt DB, differansekontantstrøm, NNV, IR, payback og vurdering av metoden, verdien av en forlengelse, kritisk belegg i de nye rommene (kap. 6 oppg. 6). Gjenskaper 2022: NV 988 363, payback 3,48, forlengelse 3 408 011.
- `k8-kapasitetsutvidelse` (2023 oppg. 4): WACC, merkvantum, arbeidskapital av merkvantumets omsetning, NV spart skatt, NNV etter skatt, salg av utstyret skattemessig gunstigst. Omtrent 4 av 10 frø har en ny kapasitetsgrense som også begrenser salget. Gjenskaper 2023 (NNV 1 044 022, endring 551 286) og kap. 11 oppg. 13 (NNV 746 576, +529 853).
- `k2-kontantstrom-egenkapital` (kap. 2 oppg. 1): prosjektets kontantstrøm, renter, kontantstrøm til egenkapitalen med serie- eller annuitetslån, og hvorfor summen til eierne er lik summen av resultatene. Gjenskaper kapittel-LF 2.1 år for år.
- Koblet inn: prognoseluke 1 og 5, prøveeksamenens trekkpott (hotell 1,5 av 9,5 i oppgave 1, kapasitet 1 av 3 i oppgave 5), og «Samme type med nye tall» under 2022 oppg. 1 og 2023 oppg. 4.

Prøveeksamen på papir (`#/prove/utskrift/<nr>`): fem oppgaver med svarlinjer, fasiten bakerst fra ny side. Valg: svar og fremgangsmåte, bare svar, eller ingen fasit. Fasiten er skjult på skjermen til man ber om den. «Tast inn svarene og få dem rettet» starter samme sett på skjerm uten klokke, og loggen viser «løst på papir». Utskriften bruker lyse farger også i mørkt tema. Settet som ble prøvd, ga 13 A4-sider med full fasit.

Flytte fremdrift (forsiden, Innstillinger): last ned fil eller kopier som tekst, hent fra fil eller lim inn tekst. Før noe endres vises en tabell med filen, enheten og resultatet etter sammenslåing. «Slå sammen» beholder enheten med flest forsøk per oppgavetype og quizkapittel, og tar med avkryssinger og prøveresultater fra begge (samme fil to ganger endrer ingenting). «Erstatt» spør først. Feiltilstander: tomt, ikke JSON, annet program, nyere versjon, ingen fremdrift, for stor fil, ukjente oppgavetyper (hoppes over med beskjed), ugyldige verdier (filtreres bort, også HTML i datofelt), sperret lagring (virker for økten, med beskjed), utklippstavle sperret (teksten vises merket).

Avgjort av eier etter bølgen: sammenslåingen beholdes slik den er (ikke bare «Erstatt»), trekkvektene for de nye oppgavetypene i prøveeksamenen beholdes, og standard fasit i utskriften er «Svar og fremgangsmåte».

Nytt verktøy: `node tools/verify.js 1000` kjører kontrollen mot kildene og etterregningen. Den fanger innsatte feil (prøvd med to bevisste feil i en kopi).

Test etter bølgen: `node tools/check.js 300` OK, `node tools/verify.js 1000` OK, `tools/e2e.js` 264 bestått (51 nye kontroller for papir og flytting).

## Bølge 6: valg mellom alternativer, repetisjon og durasjon (ferdig)

Nye generatorer (34 i alt), i `js/gen/valg.js`. Regnefunksjonene gjenskaper alle tall i kapittel-LF (43 nye kontrolltall). Hver generator er etterregnet over 1000 frø fra oppgaveteksten, med egne formler: 25 000 nye tallsvar, 0 avvik. Fire innsatte feil (én i hver regnefunksjon) ble alle fanget.

- `k6-lite-stort-anlegg` (kap. 6 oppg. 5): kritisk volum for hvert anlegg, største NNV med lite anlegg, volumet der stort slår lite, og NNV for det beste anlegget ved et oppgitt salg. Tallene trekkes slik at stort aldri er bedre allerede under lite anleggs kapasitet, så «fra hvilket salg» har ett svar. Gjenskaper 4 142, 5 562, 639 646 og 7 265.
- `k6-fortsette-avslutte` (kap. 6 oppg. 9): NNV, IR, laveste salgsverdi, laveste årlige innbetaling, kannibalisering som tapt dekningsbidrag, og fortsette eller selge etter ett år (investeringen er sunk, salgsverdien i dag er alternativverdien). Begge utfallene forekommer: omtrent 1 av 4 frø gir «selg nå», og i ca. 6 av 10 frø gir kannibaliseringen negativ NNV, men det lønner seg likevel å fortsette. Gjenskaper 678 437, 16,74 %, 697 000, 1 527 190, −67 618 og 925 620.
- `k8-egenproduksjon-kjop` (kap. 8 oppg. 12): IR før skatt på differansen, kostnadsnåverdi etter skatt for begge, forskjellen, kritisk volum, NNV av et nytt produkt og hvor mye kannibalisering det tåler. Halvparten av frøene gir kjøp som billigst. Installasjonen kostnadsføres direkte, som i LF, og det står i oppgaveteksten. Gjenskaper −673 245, −702 931, 8 994, 85 921 og 1 852.
- `k8-egenkapitalmetoden` (kap. 8 oppg. 8): NNV og IR før skatt, NNV etter skatt med totalkapitalmetoden, annuitetslån, renter, kontantstrøm til egenkapitalen og egenkapitalens internrente. Gjenskaper 60 134, 25,07 %, 75 486, terminbeløp 57 718 og hele regnearket ved 0 % (−263 440 … 408 000, sum 328 479). LF oppgir ikke selve internrenten, siden den krever målsøking. Siden regner den med skattefordelen ved samme rente (26,57 % i LF-tallene) og viser også svaret med skattefordelen regnet ved kravet.
- Koblet inn under temaene «Kritiske verdier og følsomhet» og «Nåverdi etter skatt». De er ikke lagt i prøveeksamenens trekkpott og ikke i prognoseluken på forsiden, fordi ingen av dem er gitt som egen oppgave 2016–2025 (se spørsmål 1).
- Rettet: forslaget etter bølge 5 sa «kap. 11 oppg. 12» om egenproduksjon eller kjøp. Riktig er kap. 8 oppg. 12.

Repetisjonsliste (`#/repeter`, lenket fra forsiden og Øv-siden når den ikke er tom):

- En oppgave havner i listen når et tallsvar er feil på første forsøk, når løsningen åpnes før man har svart (også «Vis alle løsninger»), eller når et tallsvar er feil eller blankt på en levert prøveeksamen. Listen viser hvilke deloppgaver som var feil, datoen og om feilen kom på en prøveeksamen.
- Rekkefølgen er eksamensvekt (sannsynlighet × vekt fra prognosen) × antall oppgaver med feil. Den store skatteoppgaven står derfor foran renteregning.
- «Samme oppgave igjen» åpner nøyaktig de samme tallene, med beskjed om hva som var feil. Er alle tallsvarene riktige på første forsøk, forsvinner oppgaven fra listen. En ny oppgave av samme type uten feil fjerner den eldste. Listen holder høyst 6 oppgaver per type.
- Treffprosenten endres ikke, og prøveeksamenen teller fortsatt ikke i den.
- Flyttes med fremdriften. Sammenslåing er idempotent, og forhåndsvisningen viser «Oppgaver å repetere». Ugyldige oppføringer (negativt nummer, HTML i deloppgavefeltet) filtreres bort. Tom liste har to tilstander: «ennå» (ingenting prøvd) og «alt er løst».

Durasjon og rentenivå: setningen «Durasjonen reduseres hvis diskonteringssatsen reduseres …» står ordrett i forlagets lysbilder til kap. 4 (`Kapittel 4-7utg.pptx` i Drive, lysbildet «Hva påvirker durasjonen?»), så den er ikke foreleserens egen. Forlagets egne tall går mot den. Den samme 7 %-obligasjonen har durasjon 2,80 ved yield 7,91 % (lysbildet) og 2,81 ved yield 4,72 % (LF 2024 oppg. 2). Obligasjon A fra eksamen 2025 gir 2,90 ved 10 % og ca. 2,91 ved 4 %. Teorisiden sier nå dette og ber om svar etter standardteorien. Selve læreboka finnes ikke i Drive og er ikke lest.

Test etter bølgen: `node tools/check.js 3000` OK (34 generatorer), `node tools/verify.js 1000` OK (71 kontrolltall, 46 000 tallsvar), `tools/e2e.js` 300 bestått (36 nye kontroller, blant annet for repetisjonslisten).

## Bølge 7: følsomhet på internrenten, leasing, IR etter skatt og quizrepetisjon (ferdig)

Nye generatorer (37 i alt), i `js/gen/ir.js`. Regnefunksjonene gjenskaper alle tall i kapittel-LF (45 nye kontrolltall, 116 i alt). Hver generator er etterregnet over 1000 frø fra oppgaveteksten med egne formler: 22 000 nye tallsvar, 0 avvik. Fire innsatte feil (kontantstrøm, fortegn på nedskrivingseffekten, effektiv skattesats, arbeidskapital i etter-skatt-kalkylen) ble alle fanget.

- `k6-folsomhet-internrente` (kap. 6 oppg. 1): kontantstrøm og internrente i basis, ny internrente når pris, variable kostnader, volum, investering, levetid og faste kostnader endres én om gangen med 10 % (eller 20 %) i ugunstig retning, og hvor mye prisen kan falle før internrenten er lik kravet. Løsningen tegner stjernediagrammet (SVG, bare linjer og tekst i temaets farger, navnene skjøvet fra hverandre) og har tabellen ved siden av. Gjenskaper 16,95 %, 0,00 %, 4,85 %, 13,19 %, 14,41 %, 15,63 % og 16,03 %. Prisen er alltid den mest kritiske variabelen (det følger av at omsetningen er større enn kontantstrømmen), men rekkefølgen etter den varierer, og 0–6 av endringene tar internrenten under kravet.
- `k8-leasing-kjop` (kap. 8 oppg. 10): lånerente etter skatt, tapt skattefordel av saldoavskrivningene, beregningsgrunnlaget i år 0, leie etter skatt, NNV av leasing mot kjøp, leasingens internrente etter skatt (målsøking) og høyeste leie som lønner seg. Halvparten av frøene har salgsverdi ved slutten (tapt salgsverdi og slipper økt skatt ved nedskriving), og saldosatsen er 20, 24 eller 30 %. Leasing og kjøp er billigst omtrent like ofte. Gjenskaper 6,24 %, 50 808, 252 192, 62 400, −8 952, 7,26 % og 48 909 (skattefordelen ved den eksakte internrenten).
- `k8-ir-etter-skatt` (kap. 8 oppg. 9, med effektiv skattesats fra oppg. 1d): kontantstrøm fra drift, internrente og NNV før skatt, NNV etter skatt, internrente etter skatt ved målsøking og effektiv skattesats. Varianter med salgsverdi lik restsaldo (som i LF), med annen salgsverdi, og uten salgsverdi og arbeidskapital (som 8.1). Effektiv skattesats er høyere enn 22 % i omtrent halvparten av frøene, og forklaringen følger tallene. Gjenskaper 8.9 (378 000, 20,42 %, 175 882, 149 747, −41 893, 217 228, 16,15 %, og 124 282 og −27 973 ved internrenten) og 8.1 (14,96 %, 15 338, 10,52 %, 29,72 %).
- Koblet inn under temaene «Kritiske verdier og følsomhet», «Nåverdi etter skatt» og (leasing) «Kassekreditt, leverandørkreditt, leasing». Ikke lagt i prøveeksamenens trekkpott eller prognoseluken, som avgjort for bølge 6.

Målsøking og toleranse. Internrenten etter skatt godtas innenfor 0,1 prosentpoeng av målsøkingssvaret, som eier avgjorde for egenkapitalmetoden. Etterregningen viste at tilnærmingen med skattefordelen holdt fast på kravet bommer mer enn det: median 0,25 prosentpoeng for leasing, 0,47 for IR etter skatt og 0,44 for egenkapitalmetoden (bølge 6), og den godtas bare i 5–9 % av frøene. Bølge 6-teksten kalte forskjellen «liten». Alle tre løsningene oppgir nå det faktiske avviket og sier om det er innenfor toleransen. Toleransen for effektiv skattesats er satt slik at et svar bygget på en internrente innenfor 0,1 prosentpoeng godtas (ca. ±0,5–0,8 prosentpoeng).

Rettet underveis: nullpunktsøket for internrente etter skatt startet på −50 % (bølge 6) og −30 %. Saldoformelen har en singularitet ved r = −20 %, og søket kunne ende ved feil rot (det skjedde for leasing i ca. 1 av 3 frø før rettingen). Alle søk starter nå på −15 %.

Quiz med repetisjon:

- Et spørsmål du svarer feil på, lagres (tid og antall feil) og kommer igjen i senere runder til du svarer riktig. Hver runde tar med de eldste feilene først, høyst fem, og fyller resten med andre spørsmål. Har kapitlet for få andre spørsmål, fylles runden med flere som venter. Svarer du riktig, forsvinner det; feil igjen øker telleren.
- Spørsmålet er merket «Repetisjon» med hvor mange ganger det er feil. Svaret sier «kommer igjen i en senere runde» eller «fjernet fra repetisjonen», og resultatet teller hvor mange som ble ryddet.
- `#/quiz/repeter` gir en runde med bare spørsmålene som venter. Quizsiden viser antallet totalt og per kapittel, forsiden og repetisjonslisten for oppgaver lenker til den. Tom tilstand har to varianter: «ennå» og «alt er løst».
- Spørsmålene får en stabil id fra teksten (hash), så nye spørsmål eller ny rekkefølge flytter ikke repetisjonen. `check.js` kontrollerer at alle 148 id-ene er unike. Endres teksten i et spørsmål, faller det ut av repetisjonen.
- Flyttes med fremdriften og vises i forhåndsvisningen («Quizspørsmål å repetere»). Sammenslåing er idempotent. Ved import filtreres ukjente spørsmål (med beskjed), negativ tid, ugyldig antall, `__proto__` og en liste i stedet for et objekt bort. Ødelagt eller utgått liste i nettleseren ved oppstart gir tom liste. Virker også med sperret lagring, for økten.
- Treffprosenten per kapittel regnes som før.

Også rettet: «Slett all lagret fremdrift» sa «ingenting å slette» når bare quizsvar eller en eksamensdato var lagret.

Test etter bølgen: `node tools/check.js 3000` OK (37 generatorer, unike quiz-id-er), `node tools/verify.js 1000` OK (116 kontrolltall, 68 000 tallsvar), `tools/e2e.js` 365 bestått (65 nye kontroller for quizrepetisjon, de tre nye typene og stjernediagrammet).

## Bølge 8: kapittel 12 og salg av driftsmiddel (ferdig)

Nye generatorer (41 i alt), i `js/gen/kreditt.js` og `js/gen/salg.js`. Regnefunksjonene gjenskaper alle tall i kapittel-LF (54 nye kontrolltall, 170 i alt). Hver generator er etterregnet over 1000 frø fra oppgaveteksten med egne formler: 34 000 nye tallsvar, 0 avvik. Fem innsatte feil (360/365 dager, tapt omsetning i stedet for tapt DB, rabatt på hele omsetningen, X5 delt på gjeld, salgssum uten skatt ved inntektsføring) ble alle fanget.

- `k12-kredittpolitikk` (kap. 12 oppg. 1 og 2): del 1 er en prosjektkalkyle der kundefordringene (omsetning · dager / 360) bindes i år 0 og frigjøres siste år, med NNV, internrente og hva lengre kredittid koster. Del 2 er strammere kredittpolitikk fra resultat og balanse: nye kundefordringer, netto redusert kapitalbehov (kunder og varelager ned, kreditorer ned øker behovet, nytt utstyr), sparte renter og reduserte tap mot tapt dekningsbidrag, administrasjon og avskrivning. Tiltaket lønner seg i 46 % av frøene. Gjenskaper 150 000, −1 050 000 / 342 000 / 742 000, 25,0 %, 133 540, og 2 550 000, 450 000, 700 000, 2 240 000, 336 000, 707 000, 1 043 000, 756 000, 1 026 000 og 17 000. LF sier ikke hvordan tallene i 12.2 er utledet. Oppgaveteksten er rekonstruert slik at de stemmer: 10 % omsetningsfall, kredittid fra 52,5 til 30 dager, varelager og kreditorer ned 10 %, tap 2 % av ny omsetning, utstyr 60 000 over 3 år.
- `k12-kontantrabatt` (kap. 12 oppg. 3, tall i 1 000 kr, 365 dager som i LF): kundefordringer for dem som tar rabatten og samlet, frigjort kapital, rabattkostnad, sparte renter, reduserte tap, netto resultatøkning, høyeste rabatt som lønner seg, og kundens effektive årsrente ved å ikke ta rabatten. Lønner seg i 41 % av frøene. Gjenskaper 1 398, 10 985, 12 383, −9 587, 1 094, 1 594, 1 342, 656, 1 998 og 405. Svarene oppgis i tusen kroner. Feltet er merket «tusen kr», «1 398 tusen» godtas, og et svar i hele kroner gir egen beskjed.
- `k12-altman-z` (kap. 12 oppg. 5): de fem forholdstallene fra en balanse og resultatlinjer, Z og sone, og hvor mye driftsresultatet må øke (eller kan falle) for å nå neste grense. Arbeidskapitalen er negativ i ca. halvparten av frøene, som i LF. Sonene fordeler seg 31 % høy risiko, 49 % gråsone og 20 % lav. Z ligger aldri nærmere en grense enn 0,03. Gjenskaper alle forholdstall og bidrag og Z = 2,8565. Grensene 1,81 og 2,99 står ikke i kildene. De er tatt fra standardteorien og oppgitt i oppgaveteksten.
- `k8-salg-driftsmiddel` (kap. 8 oppg. 3): internrente før skatt, NV spart skatt, NNV etter skatt med salgssummen inntektsført direkte og nedskrevet på saldo, NV av den økte skatten og forskjellen. Oppgaveteksten forklarer begge måtene. Gjenskaper 20,73 %, 88 000, −512 000 / 195 000 / 156 000 / 351 000, 57 910, 38 567, −550 567 … 428 000 og 77 194.
- Koblet inn: kapittel 12 får tre oppgavetyper på Øv-siden og under «Øv på kapitlet» i teorien. 8.3 ligger under temaet «Nåverdi etter skatt». Ingen av de fire er lagt i prøveeksamenens trekkpott eller prognoseluken. Kapittel 12 har ikke fått eget tema i eksamensanalysen, fordi det aldri er gitt og bare ville gitt en tom rad i varmekartet.
- Teori kap. 12: ny fremgangsmåte for Altmans Z, og grensene står i formelnoten med merknad om kilden.
- Også endret: tallfeltene godtar «tusen» (som «kr» og «%»). Z-formelen i oppgaveteksten brytes mellom leddene på smal skjerm i stedet for å rulle sidelengs.

Test etter bølgen: `node tools/check.js 3000` OK (41 generatorer), `node tools/verify.js 1000` OK (170 kontrolltall, 102 000 tallsvar), `tools/e2e.js` 406 bestått (41 nye kontroller: alle fasitsvar godtas i 390 px, ingen sidelengs rulling i 320 og 390 px, tusen kroner, fortegn på netto og negativ arbeidskapital, sone i løsningen, inntektsført NNV godtas ikke som nedskrevet, kapittel 12 i teori og Øv, utenfor trekkpotten, Tab til Sjekk, Z-formelen hel i 320 px).

Avgjort av eier etter bølgen: salg av driftsmiddel holdes utenfor prøveeksamenens trekkpott som de andre nye typene (1b). Antall dager i året følger oppgaveteksten, og teorisiden sier det (2a). Altmans grenser 1,81 og 2,99 beholdes i oppgaveteksten (3a). Fulgt opp: alle generatorer som regner med dager, oppgir antallet i teksten (leverandørkreditt 360, kredittpolitikk 360, kontantrabatt 365, opsjoner 365). Teorien for kapittel 7 (leverandørkreditt og factoring) sier nå at man skal følge oppgaveteksten, og bruke 360 og si det i svaret hvis ingenting står. Kapittel 12 sa dette fra før.

## Bølge 9: factoring, nøkkeltall og dager i året (ferdig)

Nye generatorer (43 i alt), i `js/gen/kreditt.js`. Regnefunksjonene gjenskaper alle tall i kapittel-LF og forelesningens factoringeksempel (23 nye kontrolltall, 193 i alt). Begge er etterregnet over 1000 frø fra oppgaveteksten med egne formler: 16 000 nye tallsvar, 0 avvik. Fire innsatte feil (renter av hele forskuddsperioden, varelager i kasselikviditeten, 360 i stedet for dagene i teksten, kortsiktig gjeld ikke nedbetalt) ble alle fanget.

- `k7-factoring` (kap. 7 oppg. 7b og 8, og forelesningens eksempel 7-10): kundefordringer før, det bedriften selv binder etter (marginen, og hele fakturaen til forskuddet kommer), frigjort kapital, gjennomsnittlig forskuttert beløp, renter, gebyr (prosent av kredittsalget eller per faktura), netto kostnad, kostnad i prosent av frigjort kapital, og høyeste gebyr før factoring blir dyrere enn kassekreditt. Varianter: forskudd straks eller etter 5–10 dager (halvparten), og kortere kredittid med factoring (3 av 10 frø). Da er forskuddet mindre enn den frigjorte kapitalen, og rentene regnes bare av forskuddet, som i forelesningen. Factoring er billigst i 58 % av frøene. 360 dager i 8 av 10 frø, 365 ellers, alltid oppgitt. Gjenskaper 400 000, 100 000, 300 000, 60 000, 12 600, 72 600, 24,2 % (7b), 1 500 000, 300 000, 140 000, 440 000, 1 060 000, 159 000, 169 000, 15,9 % (8) og 1 300 000, 104 000, 114 000, 8,8 % (7-10, rekonstruert løsning).
- `k12-nokkeltall-likviditet` (kap. 12 oppg. 3): arbeidskapital, balanselikviditet, kasselikviditet, gjeldsandel og kundekredittid fra balansen, frigjort kapital hvis kredittiden kommer ned på bransjesnittet, og ny balanselikviditet når den frigjorte kapitalen nedbetaler kassekreditten (øker når likviditeten er over 1, faller under 1). Tabellen viser de tre foregående årene og bransjesnittet; utviklingen er en forverring i ca. 2 av 3 frø. Balanselikviditeten er under 1 i ca. 19 % av frøene. 365 dager i 8 av 10 frø, 360 ellers. Gjenskaper 73 850, 1,36, 0,78 og 110 dager. LFs gjeldsandeler (80,2–97,1 %) lar seg ikke gjenskape fra balansen, som gir 58,7 %. Generatoren bruker total gjeld / totalkapital, og teorien sier dette.
- Koblet inn: factoring under kapittel 7 og temaet «Kassekreditt, leverandørkreditt, leasing», nøkkeltall under kapittel 12. Ingen av dem er i prøveeksamenens trekkpott eller prognosen.
- Tallfeltene godtar «dager» (som «kr», «%» og «tusen»).
- Teori: fremgangsmåte og eksempel (7.8) for factoring i kapittel 7, fremgangsmåte, to formler, begrep og eksempel (12.3) for nøkkeltall i kapittel 12, nye «typiske feil».

Dager i året, etter eiers avgjørelse (følg oppgaveteksten; står det ingenting, bruk 360 og si det). Gjennomgått alle steder:

- Teori og formelsamling (formelsamlingen bygges fra teorien): samme setning i formlene for leverandørkreditt, factoring, kundefordringer og kundekredittid. Kapittel 12 manglet regelen om 360 når ingenting står; nå med. Eksemplene 12.1 og 12.3 sier hvilket antall oppgaven bruker. Ny «typisk feil» i kapittel 7. Kildemerknaden for leverandørkreditt sier nå at forelesningens eksempel ikke oppgir antallet.
- Black–Scholes: alle kildene bruker 365, og teorien sier det og at oppgaveteksten går foran. Oppgaveteksten i `k13-opsjonsposisjoner` oppgir nå 365 dager i selve spørsmålet (før stod det bare i hintet).
- Generatorer: alle som regner med kredittdager eller dager til bortfall, oppgir antallet. `e2e.js` kontrollerer dette for alle 43 typer over 40 frø. Hotellets åpningsdager (350/360/365) er ikke en dagekonvensjon og er urørt. Renteteoriens tabell med daglig rentesrente (365) er også urørt.

Også rettet: balansetabellen fikk ikke plass i 320 px fordi alle tabellceller er `nowrap`. Radnavnene i de to nye tabellene brytes nå.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 448 bestått (42 nye kontroller).

Avgjort av eier etter bølgen: nøkkeltallstabellen snus med årene som rader, så den får plass uten sidelengs rulling på mobil (1a), og gjeldsandelen beholdes som total gjeld / totalkapital (2a). Fulgt opp: tabellen har kolonnene år, balanselikviditet, kasselikviditet, gjeldsandel (%) og kredittid (dager), med 2025 som en rad med spørsmålstegn og bransjesnittet som siste rad. Overskriftene er forkortet og står med vanlige bokstaver i denne tabellen, og teksten under forklarer forkortelsene og enhetene. Den får nå plass i 320 px, og `e2e.js` kontrollerer det (449 bestått).

## Bølge 10: quiz for factoring og nøkkeltall, åpne punkter (ferdig)

Nye quizspørsmål (162 i alt, 148 før). Alle tall er etterregnet for hånd og med et eget skript, og hvert feil alternativ er en bestemt, navngitt feil som forklaringen sier hva er. Rekkefølgen på alternativene stokkes på skjermen som før.

- Kapittel 7, factoring (6 nye, 19 i kapitlet): frigjort kapital når marginen fortsatt er bundet (feil: hele kundefordringene, 365 i stedet for 360 dager), hvorfor marginen ikke er en kostnad, kostnad i prosent (feil: delt på hele kundefordringene, sparte administrasjonskostnader glemt, bare renten), forsinket forskudd (feil: forsinkelsen glemt, marginen glemt, det bundne beløpet), kortere kredittid der rentene bare regnes av forskuddet (feil: renter av frigjort kapital, av fordringene før, med gammel kredittid), og sammenligning med kassekreditt.
- Kapittel 12, nøkkeltall for likviditet (8 nye, 11 i kapitlet): balanselikviditet, kasselikviditet og gjeldsandel fra samme balanse (feil: varelager med eller uten, brøken snudd, all gjeld i nevneren, gjeldsgrad i stedet for gjeldsandel, egenkapitalandel), hvorfor varelageret holdes utenfor, kundekredittid (feil: hele omsetningen med kontantsalg, 360 i stedet for 365, omløpshastighet), frigjort kapital når kredittiden kommer ned på bransjesnittet, og hva nedbetaling av kassekreditten gjør med balanselikviditeten over og under 1 (det samme poenget som generatoren `k12-nokkeltall-likviditet`).
- Hvert spørsmål oppgir alle tallene det trenger, siden runden stokker spørsmålene. Gjeldsandelen er total gjeld / totalkapital, som eier avgjorde etter bølge 9. Antall dager i året står i hvert spørsmål som regner med dager.
- Kapittel 12 har nå 11 spørsmål og gir en full runde på 10. Kapittel 1 (5 spørsmål) er nå det minste kapitlet.

Kontroller:

- `check.js` sjekker nå også at hvert quizspørsmål har fire ulike alternativer, et riktig svar mellom 0 og 3 og en forklaring (alle 162 består), i tillegg til unike id-er.
- `e2e.js` (13 nye kontroller): minst seks factoringspørsmål og åtte nøkkeltallspørsmål, kapittel 12 gir full runde, alle de nye spørsmålene kommer i repetisjonsrunden når de venter, feil svar gir forklaring på alle, ingen sidelengs rulling i 320 px verken på spørsmålet eller forklaringen, riktig svar står ikke på samme plass i dataene, og feil igjen holder dem i repetisjonen. Kontrollen for «kort runde» bruker nå kapittel 1 (5 spørsmål) i stedet for kapittel 12.

Åpne punkter gjennomgått mot `kilder/` (hva kan lukkes uten læreboka):

- Aktivering av installasjonskostnad: lukket. Kildene sier begge deler, og alltid i oppgaveteksten: eksamen 2018 og 2023 aktiverer installasjonen, kapittel-LF 8.12 kostnadsfører den direkte (skattefradrag 14 080 i år 0). Generatoren `k8-egenproduksjon-kjop` gjør som 8.12 og sier det i oppgaveteksten, og løsningen forklarer alternativet. Teorien for nåverdi etter skatt (kapittel 8) sier nå at man skal følge oppgaveteksten, med begge kildene.
- Gjeldsandelen i 12.3: lukket som avgjort av eier (total gjeld / totalkapital). Teorien sier fortsatt at LFs tall ikke lar seg gjenskape.
- 2025 oppg. 4 (variansen for aksje B) og 2025 oppg. 5b: lukket. Siden godtar eller viser begge, og ingen lærebok kan endre hva LF sier.
- Black–Scholes-toleransen: lukket, avgjort av eier.
- Står åpne fordi de krever læreboka eller lysbildene som bilder: Altmans grenser (1,81 og 2,99), durasjon og rentenivå, og factoring med kortere kredittid (eksempel 7-10). For 7-10 er metoden for frigjort kapital og renter den samme som i kapittel-LF 7.7b og 7.8 når kredittiden ikke endres, så det eneste som ikke er bekreftet, er at rentene regnes av forskuddet når kredittiden også blir kortere.
- Står åpent fordi det krever eier: ekte utskrift og flytting mellom fysiske enheter.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 162 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 462 bestått.

Avgjort av eier etter bølgen: de fire punktene lukkes som foreslått (1a), quizspørsmålet om factoring med kortere kredittid blir stående (2a), og bølge 11 er quiz for resten av kapittel 12 og kapittel 9 pluss funn fra mobiltesten (3a).

## Bølge 11: quiz for resten av kapittel 12 og kapittel 9 (ferdig)

Nye quizspørsmål (183 i alt, 162 før). Alle tall er regnet med et eget skript. Hvert feil alternativ er en bestemt feil, og forklaringen sier hvilken. Riktig svar står på alle fire plassene i dataene, og rekkefølgen stokkes på skjermen som før.

- Kapittel 12, kontantrabatt (6 nye): frigjort kapital (feil: de nye kundefordringene i stedet for endringen, rabattkundenes 10 dager glemt, 360 i stedet for 365 dager), rabattkostnad (feil: hele omsetningen, andelen som ikke tar rabatten, prosent av frigjort kapital), netto resultatøkning (feil: frigjort kapital som gevinst, rabatt på hele omsetningen, reduserte tap glemt), høyeste rabatt (feil: administrasjon glemt, delt på hele omsetningen, administrasjon med feil fortegn), kundens effektive årsrente (feil: enkel rente, 2 % i stedet for 2/98, hele kredittiden i stedet for de ekstra dagene), og hvorfor rabatten er dyrest når kunder som allerede betaler raskt tar den. Tallene er egne (omsetning 36 500, 365 dager), med samme metode som kapittel-LF 12.3 og generatoren `k12-kontantrabatt`.
- Kapittel 12, kredittpolitikk (4 nye, 5 med det fra før): nye kundefordringer (feil: gammel omsetning, 365 i stedet for 360 dager, reduksjonen i stedet for nivået), tapt dekningsbidrag (feil: tapt omsetning, sparte variable kostnader, fallet regnet av ny omsetning), netto redusert kapitalbehov (feil: kreditorene med feil fortegn eller glemt, bare kundefordringer), og hvilken post som ikke er en kostnad.
- Kapittel 12, Altmans Z (5 nye, 6 i alt): X1 med negativ arbeidskapital, X4 med markedsverdi og total gjeld, Z og sone (feil: fortegnet på X1 droppet, grensene forvekslet, vektene på X4 og X5 byttet), hvor mye driftsresultatet må øke for å nå 2,99 (som i generatoren `k12-altman-z`), og hvilken egenkapital X2 bruker. Grensene 1,81 og 2,99 står i spørsmålet, som avgjort for oppgaveteksten.
- Kapittel 9, prisstigning (6 nye, 14 i alt): reell internrente, lønnsomhet med nominell internrente og realkrav, deflatering, blanding av nominell kontantstrøm og realkrav, skattefordel av saldoavskrivning i faste priser, og en post med egen prisstigning.
- Kapittel 12 har nå 26 spørsmål og kapittel 9 14. Kapittel 1 (5) er fortsatt det minste.

Rettet:

- Seks eldre spørsmål i kapittel 9 og 12 hadde feil alternativer som forklaringen ikke nevnte. Den nye kontrollen i `e2e.js` fant dem. Forklaringene sier nå hva feilen er. I spørsmålet om nøyaktig realrente (5 % og 2 %) var alternativet 2,50 % ikke en feil som lot seg navngi. Det er byttet med 7,10 % (regnet motsatt vei). Id-en lages fra spørsmålsteksten, så det spørsmålet blir værende i repetisjonen.
- Mobil (funnet på skjermbildet i 320 px, ikke meldt fra brukertesten): tall som «183 028» ble brutt over to linjer i quizen, fordi tusenskillet i quizdataene var et vanlig mellomrom. Det byttes nå med hardt mellomrom når siden lastes, etter at id-en er laget, så ingen repetisjon flyttes. Gjelder alle 183 spørsmål.
- Brukertesten på mobil: meldingen for bølge 11 hadde fortsatt plassholderen «<lim inn funn …>», så ingen funn fra eier er rettet (se spørsmål 1 i rapporten).

Kontroller i `e2e.js` (33 nye): antall spørsmål per tema, at hvert feil tallalternativ i kapittel 9 og i de nye temaene i kapittel 12 står i forklaringen, kapittel 9 gir full runde, alle spørsmålene kommer i repetisjonsrunden (fem runder på høyst 10), feil svar gir forklaring, ingen sidelengs rulling i 320 px, riktig svar står på ulike plasser, feil igjen holder dem i repetisjonen, hardt mellomrom i tallene, og at id-en ikke endres av mellomrommet.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 183 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 495 bestått.

Avgjort av eier etter bølgen: ingen funn fra brukertesten på mobil (1a). Tusenskillet skal også være hardt mellomrom i teori, eksamener og resten av siden, og det tas i bølge 12 (2a).

## Bølge 12: quiz for kapittel 1 og hardt mellomrom på hele siden (ferdig)

Nye quizspørsmål (190 i alt, 183 før). Kapittel 1 har nå 12 spørsmål og gir en full runde på 10. Hvert feil alternativ er en navngitt feil som forklaringen sier hva er, og riktig svar står på alle fire plassene i dataene. Tallene er regnet på nytt for hånd.

- Netto arbeidskapital fra en balanse (feil: bare omløpsmidlene, varelageret også trukket fra, all gjeld trukket fra).
- Egenkapital fra balanseligningen (feil: bare langsiktig gjeld trukket fra, bare anleggsmidlene som eiendeler, gjelden lagt til).
- Hva positiv netto arbeidskapital betyr (feil: like mye i kontanter, overskudd, fortegnet snudd).
- Kapitalstruktur mot investerings- og arbeidskapitalbeslutninger, og hvilken post som er et omløpsmiddel.
- «Tid er penger» med 100 000 nå eller om ett år, og effisiente markeder med et resultat som legges fram før børsen åpner.
- Alt bygger på kapittel 1 i forelesningene (`kilder/forelesninger_kap1_6.md`). Kapitlet har ingen regneeksempler, så tallene er egne.

Hardt mellomrom i tusenskillet på hele siden:

- Hver gang siden viser noe, byttes mellomrommet i tall som «1 425 050» med et hardt mellomrom, rett før skjermen tegnes. Det gjelder teori, eksamener, formler, kalkulatorer, prøveeksamen, oppgavetekster og løsninger. Generatorene brukte allerede hardt mellomrom gjennom `Intl.NumberFormat`. Det var de håndskrevne tekstene i `js/data/` som hadde vanlig mellomrom.
- Bare det som vises, endres. Dataene, quiz-id-ene og lagret fremdrift er de samme. Tekstfelt (som fremdriftsteksten) holdes utenfor, så det som kopieres ut, er uendret.
- Svarfeltene og kalkulatorene godtok allerede begge typer mellomrom, så et tall som kopieres fra siden og limes inn, blir forstått.
- Brukertesten på mobil: meldingen for bølge 12 hadde ikke punkt 3 med, så ingen funn fra eier er rettet (se spørsmål 1 i rapporten).

Kontroller i `e2e.js` (17 nye):

- Kapittel 1 har minst ti spørsmål, hvert feil tallalternativ er forklart, riktig svar står på alle fire plassene, og kapitlet gir full runde.
- Alle spørsmålene kommer i repetisjonsrunden, og feil svar gir forklaring.
- Ingen sidelengs rulling i 320 px, og feil svar holder spørsmålet i repetisjonen.
- Ingen tusenskille med vanlig mellomrom på noen av 76 sider: alle teorikapitler, alle eksamenssett med lukkede fasiter, alle 43 generatorer med løsningene åpne, formler, kalkulatorer, utskrift og forside.
- Dataene og quiz-id-ene er uendret, og kalkulatoren godtar beløp med hardt mellomrom.
- Kontrollen for «kort runde» kunne ikke lenger bruke kapittel 1. Den korter nå ned kapittel 1 til fem spørsmål inne i siden.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 190 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 512 bestått.

Avgjort av eier etter bølgen: «%» og «kr» skal holdes på samme linje som tallet, og det tas i bølge 13 (2a).

Funn fra eiers brukertest av bølge 12 (rettet i samme bølge):

- Mobil: Formler og Quiz var ikke synlige i bunnmenyen, og måtte finnes under «Slå opp» på forsiden. Bunnmenyen har plass til fem knapper i 320 px, så den er uendret. I stedet viser Teori, Formler og Quiz nå en rad øverst på mobil med de tre sidene, så man bytter mellom dem med ett trykk. Raden vises ikke på andre sider, ikke på desktop (der toppmenyen har alle sju) og ikke på utskrift.
- PC og mobil: «ØKAD 221» på forsiden, «Øv» på Øv-siden og «Eksamensanalyse» på analysen gjorde ingenting. En lenke til siden man står på, endrer ikke adressen, så siden ble ikke tegnet på nytt og man ble stående der man var. Nå vises siden på nytt fra toppen. Lenker til andre sider virket hele tiden, og de virker som før.
- Kontroller i `e2e.js` (22 nye etter rapporten): raden vises på Teori, Formler og Quiz i 320 px med riktig side markert, ikke på andre sider eller på desktop, uten sidelengs rulling og med trykkflater på minst 44 px. Ett trykk tar deg fra Teori til Quiz. Lenken til siden man står på, viser siden på nytt fra toppen (fire sider), og vanlige lenker virker som før.

- Chrome og Safari på PC: forsiden var blank, «Øv» viste Prøveeksamen, «Eksamensanalyse» viste Tidligere eksamener, og «ØKAD 221» gjorde ingenting. Fanen ble markert, men innholdet ble stående. Årsaken var at en innholdsblokkering i nettleseren (reklame- eller sporingsblokker) stoppet filen `js/data/analyse.js`, fordi navnet ligner et sporingsskript. Uten den filen mangler prognosen og temaene, og forsiden, Øv og analysen krasjet. Prøveeksamen, eksamener, teori og quiz bruker ikke prognosen og virket. Feilen er gjenskapt ved å blokkere filen i Chromium.
  - Første forklaring (at Safari blandet gamle og nye filer fra mellomlageret) var feil. Det som ble gjort da, beholdes fordi det gjør siden mer robust: menykoden tåler at raden mangler, alle filer har versjonsnummer (`?v=13`), og en side som krasjer, viser en feilmelding med knapp for å laste på nytt i stedet for innholdet fra forrige side.
  - Rettet: filen heter nå `js/data/prognose.js`. Blir en fil likevel stoppet, sier siden hvilken, og at det trolig er en blokker som må slås av for siden.
  - Kontroller i `e2e.js` (15 nye): ingen skriptfil har et navn som blokkere stopper (analy, track, stat, ads og lignende), siden sier fra og blir aldri blank eller viser forrige side når `prognose.js`, `eksamen-b.js` eller `kreditt.js` blokkeres, navigasjon uten raden i `index.html`, samme versjonsnummer på alle filer, og feilmelding med vei videre når en side krasjer.

Test etter rettingene: `node tools/check.js 3000` OK, `node tools/verify.js 1000` OK (193 kontrolltall), `tools/e2e.js` 549 bestått.

Ønske fra eier etter at rettingene var merget: varmekartet på Eksamensanalyse viser nå hele årstall (2016–2025, ikke 16–25), og kolonnen «Sett» heter «Gitt» og viser «8 av 10». Teksten over tabellen forklarer at «Gitt» er hvor mange av de ti eksamenssettene temaet var med i, og «Sist» er siste år det kom. Varmekartet har også fått en smal kolonne helt til venstre med kapittel i læreboka («Kap.»), hentet fra temaenes kapitler i `prognose.js`, med lenke til teorien for kapitlet. Versjonsnummeret er økt til `?v=14`. Fire nye kontroller i `e2e.js`, `tools/e2e.js` 553 bestått.

Regler fra nå: ingen filnavn som ligner sporing eller reklame (analyse, analytics, track, stats, ads, banner). Og øk versjonsnummeret (`?v=`) på alle filene i `index.html` i hver bølge som endrer JS eller CSS. `e2e.js` sjekker at alle har samme nummer.

## Bølge 13: hardt mellomrom før «%» og «kr» (ferdig)

Tall og enhet skilles ikke lenger over to linjer på mobil (som «12,5» på én linje og «%» på neste, eller «1 425 050» og «kr»).

- Samme vei som tusenskillet i bølge 12: hver gang siden viser noe, byttes mellomrommet med et hardt mellomrom rett før skjermen tegnes. Det gjelder mellom et tall og «%», mellom et tall og «kr», og mellom «kr» og et tall etter («kr 500», «kr −3»). Teori, eksamener, formler, kalkulatorer, prøveeksamen (også levert og på papir), quiz, oppgavetekster og løsninger.
- «kr» må stå som eget ord. «5 kroner», «10 kreditt» og «3 krav» er urørt.
- Står tallet og enheten i hver sin tekstnode (som `<b>7,5</b> %`), får også det hardt mellomrom.
- Bare det som vises, endres. Dataene, quiz-id-ene, lagret fremdrift og tallformatet i koden (`U.pct`, `U.kr`) er de samme. Tekstfelt (fremdriftsteksten) holdes utenfor.
- Svarfeltene godtok allerede hardt mellomrom, så et svar som kopieres fra siden («12,5 %»), blir forstått.
- Endringen ligger i `js/app.js` (`nb` og `nbJoin`). Versjonsnummeret er økt til `?v=15`.
- Brukertesten av bølge 12: meldingen for bølge 13 hadde ingen funn. Funnene fra brukertesten (raden Teori · Formler · Quiz, lenken til siden man står på, blank forside i Chrome og Safari) ble rettet etter bølge 12 og er merget. Ingen nye funn er rettet (se spørsmål 1 i rapporten).

Kontroller i `e2e.js` (11 nye, 5 endret):

- Ingen løs «%» eller «kr» etter et tall på noen av 77 sider (alle teorikapitler, alle eksamenssett, alle 43 generatorer med løsningene åpne, formler, kalkulatorer, utskrift, quiz og forside). Kontrollen leser teksten også på tvers av tekstnoder, og den fant 152 løse tilfeller på fire sider med koden fra bølge 12.
- Levert prøveeksamen og ti quizspørsmål med forklaring.
- Kanttilfeller: «kroner», «kreditt», «krav», «kr 500», «kr −3», «12 kr.» og tall i egen node.
- Teori- og eksamensdataene og tallformatet i koden er uendret. Quiz-id-ene sammenlignes nå med id-er regnet fra de rå datafilene utenfor nettleseren (den gamle kontrollen gjettet de rå tekstene ved å bytte tilbake alle harde mellomrom, og det gikk ikke når dataene selv har hardt mellomrom før «%»).
- Svar med hardt mellomrom før «%» godtas, og teori og oppgave med løsninger gir ingen sidelengs rulling i 320 px.
- Endret: tre kontroller som lette etter «15,9 %», «58,7 %» og «100 %» med vanlig mellomrom, papirfasiten, som sammenlignet med vanlig mellomrom, og id-kontrollen fra bølge 12, som nå bruker den samme sammenligningen.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 190 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 564 bestått.

## Bølge 14: hardt mellomrom før «dager», «år», «tusen» og «prosentpoeng» (ferdig)

Utvidelse av bølge 13. Tall og enhet skilles ikke over to linjer på mobil for noen av enhetene som står etter tall på siden.

- Hardt mellomrom mellom et tall og «dager», «år», «tusen» og «prosentpoeng». Formen med -s tas med («30 dagers kreditt», «3 års levetid»), fordi den også hører til tallet.
- «1 398 tusen kr» holdes samlet i sin helhet: det er også hardt mellomrom mellom «tusen» og «kr» når «tusen» står etter et tall.
- Enheten må stå som eget ord. «årlig», «tusenlapper» og «dagen» er urørt. «i år 1» er urørt, fordi tallet står etter («år 1» er et årsnummer i en tabell, ikke en enhet).
- Tall og enhet i hver sin tekstnode (som `<b>45</b> dager`) får også hardt mellomrom, som i bølge 13.
- Bare visningen endres, på samme sted som før (`nb` og `nbJoin` i `js/app.js`). Dataene, quiz-id-ene, lagret fremdrift og tallformatet i koden er de samme. Svarfeltene godtok allerede «dager» og «tusen» med hardt mellomrom.
- Versjonsnummeret er økt til `?v=16`.
- Brukertesten av bølge 13: meldingen for bølge 14 hadde fortsatt plassholderen «<lim inn funn …>», så ingen funn fra eier er rettet (se spørsmål 1 i rapporten).

Kontroller i `e2e.js` (10 nye, 1 endret):

- Ingen løs enhet etter et tall på noen av 77 sider (alle teorikapitler, alle eksamenssett, alle 43 generatorer med løsningene åpne, formler, kalkulatorer, utskrift, quiz og forside), lest også på tvers av tekstnoder. Kontrollen ser etter alle seks enhetene, og at hver av de fire nye faktisk forekommer. Med koden fra bølge 13 fant den 39 løse tilfeller på fem sider.
- Levert prøveeksamen og ti quizspørsmål med forklaring.
- Kanttilfeller: «dagers», «års», «årlig», «i år 1», «dagen», «tusenlapper», «tusen kr» og tall i egen node.
- Teori- og eksamensdataene og quiz-id-ene er uendret (id-ene sammenlignet med de rå datafilene).
- Svar med hardt mellomrom før «dager» og «tusen» godtas, og oppgave med løsninger gir ingen sidelengs rulling i 320 px.
- Endret: kontrollen for lånekalkulatoren lette etter «0 år» med vanlig mellomrom.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 190 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 574 bestått.

## Bølge 15: åpne punkter og de siste enhetene (ferdig)

Brukertesten på mobil av bølge 13 og 14: meldingen for bølge 15 hadde fortsatt plassholderen «<lim inn funn …>», så ingen funn fra eier er rettet (se spørsmål 1 i rapporten).

Åpne punkter gjennomgått mot `kilder/`:

- Factoring med kortere kredittid (eksempel 7-10): lukket. At rentene regnes av forskuddet, står i inndataene på lysbildet («13 % rente på forskudd»), som ikke er rekonstruert, og kapittel-LF 7.7b gjør det samme («Renter forskuttert beløp»). Forskuddet er 80 % av fordringene som står ute med den nye kredittiden. Resten av den frigjorte kapitalen kommer av at kundene betaler raskere, og den koster ingen renter. Det eneste som var rekonstruert, var regnestykket, og det følger direkte av inndataene. Generatoren `k7-factoring`, teorien og quizspørsmålet regner slik allerede, så ingen kode er endret. Kildemerknaden i `kilder/forelesninger_kap7_13.md` sier nå dette.
- Durasjon og rentenivå: lukket. Svaret siden gir, følger av definisjonen og trenger ikke læreboka. Durasjonen er et snitt av tidspunktene, vektet med nåverdien av hver betaling. Når renten øker, faller vekten på de sene betalingene mer enn på de tidlige, så snittet flytter seg mot nå. Regnet ut: dD/dy = −Σ (t − D)² · wₜ / (1 + y), som er negativ for alle obligasjoner med mer enn én betaling (for en nullkupong er durasjonen lik løpetiden). Forlagets tall og LF 2024 og 2025 stemmer med dette. Setningen på forlagets lysbilde er feil, og teorisiden sier allerede det. Uansett hva læreboka sier, er svaret på siden riktig. Vil eier vite om boka har samme feil, kan punktet åpnes igjen (spørsmål 2).
- Står åpent: Altmans grenseverdier (1,81 og 2,99) krever læreboka. Ekte utskrift og flytting mellom fysiske enheter krever eier.

Hardt mellomrom før de siste enhetene. Bølge 14 sa at tall ikke lenger ble brutt fra enheten noe sted. Det stemte ikke helt. Et søk i dataene etter ord som står rett etter et tall, fant seks enheter til: «prosent», «mill.», «millioner», «mnd.», «måned(er)» og «timer» (som «2,5 millioner kr», «114,6 måneder» og «Eksamen varer 4 timer»). Med koden fra bølge 14 stod de løst på blant annet Eksamensanalysen, prøveeksamenen, papirutgaven og teori for kapittel 4 og 7.

- De seks får hardt mellomrom på samme måte som før (`nb` i `js/app.js`), også i formen med -s («3 måneders kreditt») og når tallet står i egen node. «mill. kr» og «millioner kr» holdes samlet som «tusen kr».
- Enheten må stå som eget ord: «prosentvis», «millionærer», «milliarder» og «timeregnskap» er urørt.
- Ord som teller ting («enheter», «terminer», «aksjer», «rom») er holdt utenfor. De er ikke enheter, og et linjeskift foran dem er ikke feil.
- Bare visningen endres. Dataene, quiz-id-ene og lagret fremdrift er de samme. Versjonsnummeret er økt til `?v=17`.

Kontroller i `e2e.js` (7 nye): ingen løs enhet etter et tall på 77 sider med alle tolv enhetene, at kontrollen faktisk fant de nye enhetene, quizen med forklaringer, kanttilfeller («millionærer», «timeregnskap», «prosentvis», «mill. kr», «måneders», tall i egen node), uendrede quiz-id-er og data, og teori for kapittel 4 uten sidelengs rulling i 320 px. Med koden fra bølge 14 feilet tre av dem.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 190 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 581 bestått.

Avgjort av eier etter bølgen: brukertesten på mobil er gjort, uten funn (1a). Durasjonspunktet er lukket (2a). De seks nye enhetene er riktig valgt, og ord som teller ting holdes utenfor (3a). Ingen kodeendring trengtes.

## Bølge 16: quiz for kapittel 2, 3, 5 og 6 (ferdig)

Nye quizspørsmål (206 i alt, 190 før). Kapittel 2, 3, 5 og 6 har nå 16 hver. Alle tall er regnet med et eget skript. Hvert feil alternativ er en navngitt feil, og forklaringen sier hvilken. I de nye spørsmålene står riktig svar på hver av de fire plassene i hvert kapittel. Rekkefølgen stokkes på skjermen som før.

- Kapittel 2, kontantstrøm: hvor mye arbeidskapital som frigjøres siste år (feil: fallet året før, det som ble bundet i år 0, det høyeste nivået), summen av prosjektets kontantstrøm over levetiden er lik summen av driftsresultatene (feil: salgsverdien glemt, investeringen glemt, avskrivningene ikke lagt til), materialer på lager verdsatt til salgsverdien (feil: historisk kost, gjenanskaffelsesverdi, null), og uoppsigelig leie mot tapt fremleie (feil: leien tatt med, bare leien, fremleie minus leie). Bygger på AS Trevare og AS Skipsverft i forelesningen. Tallene i spørsmålet om arbeidskapital er egne.
- Kapittel 3, renteregning: avdraget i år 2 på et annuitetslån (feil: avdraget i år 1, serielånets avdrag, rentedelen), sluttverdi av en annuitet (feil: uten renter, nåverdien, forskuddsannuitet), nåverdi av ulike beløp (feil: udiskontert sum, sluttverdien, ett år for mye), og effektiv rente med kvartalsvis godskriving (feil: nominell rente, perioderenten, kontinuerlig forrentning). Tallene er fra eksemplene i forelesningen.
- Kapittel 5, andre lønnsomhetsmetoder: diskontert payback (feil: vanlig payback, delt på første års nåverdi, rundet opp), udelbare prosjekter der rangering etter nåverdiindeks gir feil utvalg (feil: indeksrangeringen, en kombinasjon som sprenger budsjettet, bare det største prosjektet), hvor mye eierne taper på et payback-krav (feil: udiskontert, negativ NNV glemt, bare tapet i det ene prosjektet), og at ROI er et annet navn for ARR. Tallene er egne.
- Kapittel 6, prosjektanalyse: kritisk variabel enhetskostnad (feil: feil retning, NNV i stedet for nåverdiannuitet, delt på dekningsbidraget), finansiell break-even (feil: regnskapsmessig, bare faste kostnader, bare investeringen), kritisk prisfall når salget varierer (feil: udiskontert mengde, NNV delt på gjennomsnittlig mengde, nåverdiannuitet delt på gjennomsnittlig mengde) og hvilken risiko en veldiversifisert investor bærer. Bygger på eksempel 6.1 og 6.3 i forelesningen. Tallene i spørsmålet om varierende salg er egne.
- De nye spørsmålene tar for seg andre deler av stoffet enn de eldre. Unntaket er effektiv rente, der det eldre spørsmålet har månedlig godskriving og det nye kvartalsvis. ARR er holdt utenfor som regnespørsmål, fordi kildene sier at det ikke er etablert praksis for hvilken variant som brukes.

Rettet: den nye kontrollen fant 42 feil tallalternativer i de eldre spørsmålene i kapittel 2, 3, 5 og 6 som forklaringen ikke nevnte. Forklaringene sier nå hva feilen er. I fem spørsmål var et alternativ ikke en feil som lot seg navngi. Det er byttet med en navngitt feil: 48 % ble 72,8 % (tre år med rentesrente), 318 000 ble 344 098 (bare de første 20 årene), 12,0 år ble 20,5 år (firedobling), 24 % ble 36 % (kontantstrøm i stedet for resultat), og 0,43 ble 0,177 (NNV delt på nåverdien av innbetalingene). Id-en lages fra spørsmålsteksten, så spørsmålene blir værende i repetisjonen.

Brukertesten på mobil: meldingen hadde fortsatt plassholderen «<funn>». Eier meldte ingen funn etter bølge 15, så ingenting er rettet.

Versjonsnummeret er økt til `?v=18`.

Kontroller i `e2e.js` (25 nye): minst 16 spørsmål i hvert av de fire kapitlene, hvert feil tallalternativ forklart i hele kapitlet, riktig svar på alle fire plassene i de nye spørsmålene, full runde i hvert kapittel, alle 16 nye spørsmål i repetisjonsrunden (to runder på åtte), feil svar gir forklaring, ingen sidelengs rulling i 320 px, feil igjen holder dem i repetisjonen, og quiz-id-ene stemmer med de rå dataene. Med de eldre forklaringene feilet fire av dem.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 206 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 606 bestått.

Avgjort av eier etter bølgen: de fem byttede alternativene beholdes (1a), og kontrollen av forklarte feilalternativer skal gjelde alle 13 kapitler (2a). Fulgt opp i bølge 17.

## Bølge 17: forklarte feilalternativer i alle kapitler, quiz for kapittel 10 og 13 (ferdig)

Kontrollen fra bølge 16 gjelder nå alle 13 kapitler. Den fant 54 feil tallalternativer som forklaringen ikke nevnte, i kapittel 4 (5), 7 (7), 8 (8), 10 (7), 11 (12), 12 (5) og 13 (10). I kapittel 12 lå de i eldre spørsmål som bølge 11 ikke dekket.

- Forklaringene sier nå hva hver feil er. Eksempler: «1 472 727 framskriver NNV ett år», «244 000 er summen av avskrivningene, ikke restsaldoen», «0,15 setter risikofri rente i telleren», «7 200 legger premien til i stedet for å trekke den fra».
- 13 alternativer var ikke en feil som lot seg navngi, og er byttet. Spørsmålsteksten er urørt, så id-en og repetisjonen er den samme.
  - Kapittel 7: 11,39 % ble 1,00 % (perioderenten), 13,00 % ble 6,15 % (bare et halvt år), og 10,09 % ble 8,24 % (provisjonen glemt).
  - Kapittel 8: 2,78 % ble 3,85 % (delt på 0,78), 2,46 % ble 3,00 % (skatten glemt), og 17 200 ble 15 840 (bare oppjusteringen skattlagt).
  - Kapittel 10: 0,40 ble 3,33 (delt på variansene).
  - Kapittel 11: 10,5 % ble 9,0 % (bare risikopremien), 8,50 % ble 7,20 % (bare egenkapitaldelen), og 0,033 ble 0,040 (markedets varians uten beta).
  - Kapittel 12: 180 000 ble 147 945 (365 dager i stedet for 360), og 54 000 ble 54 000 000 (glemt å dele på dagene).
  - Kapittel 13: 380 ble 22 (premien, ikke en kurs).
- Alle nye tall i forklaringene er regnet med et eget skript.

Nye quizspørsmål (214 i alt, 206 før). Kapittel 10 har nå 17 og kapittel 13 18. Riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel.

- Kapittel 10, eksempel 10-2 til 10-4 i forelesningen: kovariansen fra en simultanfordeling (feil: avvikene ikke trukket fra forventningene, korrelasjonen, produktet av forventningene), standardavviket til en 50/50-portefølje med negativ korrelasjon (feil: veid snitt, kovariansen glemt, variansen), geometrisk årlig avkastning for Hovedindeksen (feil: logavkastning, uten rentesrente, feil antall år), og logavkastning over én dag (feil: aritmetisk avkastning, kronebeløp, delt på sluttkursen).
- Kapittel 13, eksempel 13-2 til 13-4: verdien av kjøpsopsjonen i binomialmodellen (feil: uten lånet, lånet ikke diskontert, sannsynligheten brukt), kursen der aksjer og opsjoner gir samme gevinst (feil: opsjonens nullpunkt, dagens kurs, innløsningskursen), gevinst på salgsopsjoner (feil: premien glemt, behandlet som kjøpsopsjon, premien lagt til), og nullpunktet for kjøper av salgsopsjon (feil: premien lagt til, premien glemt, trukket fra dagens kurs).

Versjonsnummeret er økt til `?v=19`.

Kontroller i `e2e.js` (13 nye): hvert feil tallalternativ er forklart i alle 13 kapitler (feilet med 54 treff før rettingene), riktig svar på alle fire plassene i hvert kapittel, antall spørsmål i kapittel 10 og 13, at alle åtte nye spørsmål finnes og har riktig svar på alle fire plassene, full runde i begge kapitlene, alle nye spørsmål i repetisjonsrunden, feil svar gir forklaring, ingen sidelengs rulling i 320 px, feil igjen holder dem i repetisjonen, og uendrede quiz-id-er.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 214 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 619 bestått.

Avgjort av eier etter bølgen: de 13 byttede alternativene beholdes (1a), og bølge 18 gir nye spørsmål til kapittel 8 og 11 (2a).

## Bølge 18: quiz for kapittel 8 og 11 (ferdig)

Nye quizspørsmål (222 i alt, 214 før). Kapittel 8 og 11 har nå 18 hver. Alle tall er regnet med et eget skript og stemmer med eksemplene i forelesningen. Hvert feil alternativ er en navngitt feil, og riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel.

- Kapittel 8, investeringer og skatt (eksempel 8-1, 8-3, 8-4 og 8-7): kontantstrøm etter skatt med lineær avskrivning (feil: hele kontantstrømmen skattlagt, avskrivningen ikke lagt tilbake, skatten), nåverdien i år 0 av spart skatt på saldoen etter levetiden (feil: ikke diskontert, hele saldoen skattlagt med en gang, med og uten diskontering), NNV etter skatt med samlet skatteledd (feil: skattefordelen glemt, skatten på hele investeringen, delt på kravet alene) og internrente etter skatt ved lineær interpolering (feil: midtpunktet, regnet fra feil ende, andelen lest som prosentpoeng). Tallene i interpoleringen er egne, fordi tallene i eksempel 8-7 manglet.
- Kapittel 11, risiko og avkastning (eksempel 11-3 og 11-4): WACC trinn for trinn med KVM for både egenkapital og gjeld (feil: skattejusteringen glemt, vektene byttet, bare egenkapitalkostnaden), gjeldskostnad før skatt etter KVM (feil: etter skatt, beta ganget med hele markedsavkastningen, bare risikopremien), hva beta 1,23 betyr når markedet stiger 2 % (feil: beta lest som prosent, lagt til, delt), og beta fra kovarians og markedets standardavvik (feil: delt på standardavviket, brøken snudd, ganget med variansen).
- Brukertesten på mobil: meldingen hadde fortsatt plassholderen «<funn>», så ingen funn er rettet.

Endret kontroll: testen for at en runde fylles med flere som venter når kapitlet har for få andre spørsmål, gikk ut fra at kapittel 8 hadde 14 spørsmål. Den lar nå alle unntatt fire vente, uansett antall. Versjonsnummeret er økt til `?v=20`.

Kontroller i `e2e.js` (11 nye): antall spørsmål i kapittel 8 og 11, at alle åtte nye spørsmål finnes og har riktig svar på alle fire plassene, full runde i begge kapitlene, alle nye spørsmål i repetisjonsrunden, feil svar gir forklaring, ingen sidelengs rulling i 320 px, feil igjen holder dem i repetisjonen, og uendrede quiz-id-er. Kontrollen fra bølge 17 bekrefter at alle feil tallalternativer fortsatt er forklart i alle kapitler.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 222 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 630 bestått.

Avgjort av eier etter bølgen: bølge 19 er en gjennomgang av prøveeksamenen på mobil (a).

## Bølge 19: prøveeksamenen på mobil (ferdig)

Gått gjennom i 320 og 390 px: start, tidtaking, svarfelt, oppgavetekster og tabeller, levering og retting. Det som var tungt å bruke:

- Klokkeraden (klokke, antall svar, Avbryt, Lever) brøt over tre linjer og var 103 px høy i 320 px (121 px i 390 px). Med toppteksten og bunnmenyen gikk omtrent en tredjedel av skjermen til faste felt. Nå er den én rad på 59 px. Telleren står som «12/35 svar» på mobil og «12 av 35 tallsvar fylt ut» på PC og for skjermleser.
- Det man hoppet til, havnet bak klokkeraden: overskriften «Oppgave 5» og svarfelt som ble rullet fram. Avstanden fra toppen settes nå etter den faktiske høyden på raden, også når «Tiden er ute» gjør raden høyere. Den nullstilles når raden forsvinner (levert eller annen side).
- Levering med tomme felt sa bare «7 av 35 tallsvar er ikke fylt ut». Nå står det hvor: «oppgave 2 (3), oppgave 5 (4)». Velger man å ikke levere, havner man på første tomme felt, synlig under raden.
- Resultattabellen etter levering var 930 px bred i 292 px, så vekt, riktige svar og poeng lå utenfor skjermen. Oppgavenavnene brytes nå, og hele tabellen får plass i 320 px.
- Tidsvalget var 40 px høyt. Nå er det 44 px, som de andre trykkflatene.
- Funnet underveis: i noen sett rullet siden sidelengs i 320 px etter levering. Excel-formler i løsningene (som `=AVDRAG(3,45%/12;60;-330000)`) er ett langt ord uten mellomrom. De får nå et bruddpunkt (`<wbr>`) etter hvert semikolon når siden tegnes, så de brytes mellom argumentene og aldri inni et tall. `<wbr>` er ikke et tegn, så formelen som kopieres til Excel, er uendret. Gjelder alle sider. Feilen fantes også på Øv-siden, men kontrollen der kjørte i 390 px.

Prøvd og ikke tatt med: tabellene i oppgaveteksten må rulles sidelengs i 320 px (24 av 37 tabeller i alle 43 oppgavetyper, de fleste årstabeller med fem–sju tallkolonner). Radnavn som brytes og tettere celler ga bare to færre, og gjorde nøkkeltallstabellen fra bølge 9 for bred. Det trenger en egen løsning (se neste bølge).

Brukertesten på mobil: ingen funn meldt.

Endret i `js/app.js` (`mockPad`, `wbrCode`, telleren og leveringen) og `css/style.css`. Versjonsnummeret er økt til `?v=21`.

Kontroller i `e2e.js` (34 nye), i både 320 og 390 px: tidsvalget og knappene har trykkflate på minst 44 px, klokkeraden er én rad og høyst 64 px, Lever går ikke ut over kanten, telleren er kort på skjermen og hel for skjermleser, oppgaveoverskrift og svarfelt havner under raden, også når tiden er ute, beskjeden ved levering sier hvilke oppgaver som mangler svar, «ikke lever» tar deg til første tomme felt og lar prøven stå, resultattabellen får plass med poengkolonnen synlig, ingen sidelengs rulling etter levering, og avstanden fra toppen nullstilles etter levering og ved sidebytte. I tillegg: alle 43 oppgavetyper med løsningene åpne uten sidelengs rulling i 320 px, Excel-formlene får bruddpunkt etter hvert semikolon, og formlene har ingen usynlige tegn. På PC står telleren med hele teksten.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 222 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 664 bestått.

Avgjort av eier etter bølgen: brede tabeller skal vise at de kan rulles, holde første kolonne fast og snus der det hjelper (a).

## Bølge 20: brede tabeller på mobil (ferdig)

Kartlagt i alle 43 oppgavetyper med løsningene åpne: 70 tabeller. I 320 px fikk bare 13 plass, og ingenting viste at resten fortsatte til høyre. Løsningstabellene har enda mindre plass enn oppgaveteksten (234 px mot 292 px), fordi de er rykket inn. Det meste er årstabeller med fem–tolv poster over fem–sju år. De får ikke plass på en telefon uansett, så målet er at de er lette å lese mens man ruller.

- Årstabeller med høyst tre poster og minst fire år (som «År 0–5» med én rad «Kontantstrøm») vises snudd på mobil, med årene som rader. Tabeller som allerede har årene eller månedene som rader, snus ikke. De lange overskriftene i den snudde tabellen brytes. 10 tabeller snus, og 8 av dem får nå plass i 320 px. Med flere poster ville den snudde tabellen blitt like bred, så de blir som før.
- Begge tabellene ligger på siden, og CSS velger hvilken som vises. Utskrift og PC viser originalen. Skjermleseren leser bare den som vises.
- En tabell som fortsatt er bredere enn skjermen, får:
  - fast første kolonne, så radnavnet står mens tallene ruller forbi
  - en strek i høyre kant så lenge det er mer å se, som forsvinner ved enden (ingen skygge, etter utformingsreglene)
  - linjen «Tabellen er bredere enn skjermen. Rull sidelengs for å se resten →» under
  - fokus med tastatur (Tab), med rollen «region» og navn for skjermleser, så den kan rulles med piltastene
- Dette oppdateres når skjermen endrer bredde, og når en løsning eller et panel åpnes (`ResizeObserver`). Tabeller som får plass, får ingen av delene.
- Gjelder alle sider: oppgaver, løsninger, prøveeksamen og papirutgave, eksamenssett, teori og analyse.
- Prøvd i bølge 19 og ikke gjentatt: å bryte radnavn i alle tabeller gjorde andre tabeller bredere. Den faste kolonnen endrer ikke bredden.

Endret i `js/app.js` (`turnTable`, `scrollMark` og `wideTables`, på samme sted som de harde mellomrommene) og `css/style.css`. Versjonsnummeret er økt til `?v=22`.

Kontroller i `e2e.js` (15 nye):

- I 320 og 390 px, i alle 43 oppgavetyper med løsninger: hver tabell som er bredere enn skjermen, har fast første kolonne, strek, hint, tastaturfokus og rolle. Ingen tabell som får plass, har hint. Minst åtte årstabeller vises snudd, og skjermleseren leser bare den som vises.
- Den snudde tabellen har de samme tallene med årene som rader og får plass i 320 px.
- Utskrift viser originalen.
- En tabell med månedene som rader snus ikke.
- Streken forsvinner ved enden, og første kolonne står fast mens man ruller.
- Fra mobil til PC og tilbake følger tabellene med, og siden ruller ikke sidelengs.
- Eksamenssett, teori, analyse og papirutgaven, også i paneler som åpnes.
- På PC vises originalen.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 222 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 679 bestått.

Avgjort av eier etter bølgen: bølge 21 er brukertesten av bølge 19 og 20, og deretter quiz for kapittel 1 og 9 (a).

## Bølge 21: quiz for kapittel 1 og 9 (ferdig)

Brukertesten på mobil av bølge 19 og 20: eier svarte «a» uten å melde funn, så ingenting er rettet.

Nye quizspørsmål (230 i alt, 222 før). Kapittel 1 har nå 16 og kapittel 9 18, så alle kapitler har minst 16. Alle tall er regnet med et eget skript. Hvert feil alternativ er en navngitt feil, og riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel.

- Kapittel 1 (forelesningen har ingen regneeksempler, så tallene er egne):
  - Hva finansieringsproblemet gjelder (feil: investeringsproblemet, arbeidskapital, utbyttepolitikk).
  - Langsiktig gjeld fra balanseligningen (feil: bare anleggsmidlene som eiendeler, netto arbeidskapital, egenkapitalen glemt).
  - Hvordan netto arbeidskapital endres når varelageret finansieres med kassekreditt (feil: bare varelageret, bare gjelden, begge lagt sammen).
  - Hva det tredje læringsmålet handler om (feil: de to andre læringsmålene og en påstand som ikke er et læringsmål).
- Kapittel 9, prisstigning (eksempel 9-1, 9-3 og 9-4 i forelesningen):
  - At nominell kontantstrøm med nominelt krav gir samme nåverdi som faste priser med realkrav, 889 996 begge veier (feil: nominelt beløp med realkrav, faste priser med nominelt krav, ikke diskontert).
  - Netto kontantstrøm når inntekter og kostnader stiger med ulik sats (feil: nettobeløpet justert med den ene eller den andre satsen, satsene byttet).
  - Realverdien av gjeld som betales om tre år (feil: uten rentesrente, ganget i stedet for delt, bare ett år).
  - Kjøpekraften av et bankinnskudd etter ett år (feil: enkel tilnærming, ganget med prisstigningen, nominelt beløp).

Versjonsnummeret er økt til `?v=23`.

Kontroller i `e2e.js` (9 nye): antall spørsmål i kapittel 1 og 9, at alle åtte nye spørsmål finnes og har riktig svar på alle fire plassene, alle i repetisjonsrunden, feil svar gir forklaring, ingen sidelengs rulling i 320 px, feil igjen holder dem i repetisjonen, og uendrede quiz-id-er. Kontrollen fra bølge 17 bekrefter at alle feil tallalternativer fortsatt er forklart i alle kapitler.

Test etter bølgen: `node tools/check.js 3000` OK (43 generatorer, 230 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (193 kontrolltall, 118 000 tallsvar), `tools/e2e.js` 688 bestått.

## Bølge 22: to nye oppgavetyper og quiz for kapittel 4, 6 og 8 (ferdig)

Meldingen hadde plassholderen «<funn>». Eier svarte «Begge» på forslaget om flere quizspørsmål i kapitlene med mest eksamensvekt og flere oppgavetyper fra kapitteloppgavene. Ingen funn fra bruk er rettet.

Nye generatorer (45 i alt), i `js/gen/k4.js`. Valgt fordi de har full løsning i kapittel-LF og ingen generator fra før. 4.12 (spiller mot stadion) er holdt utenfor, fordi den er for lik `k4-to-prosjekter-fisher`. Regnefunksjonene gjenskaper alle tall i kapittel-LF (24 nye kontrolltall, 217 i alt). Begge er etterregnet over 1000 frø fra oppgaveteksten med egne formler: 11 000 nye tallsvar, 0 avvik. Fire innsatte feil ble alle fanget: én eksponent for mye i sluttverdien, arbeidskapitalen ikke frigjort, feil royalty og prisendringen redusert med royaltyandelen.

- `k4-modifisert-internrente` (kap. 4 oppg. 13):
  - Spørsmål: kontantstrøm i år 1, NNV, internrente, sluttverdien av innbetalingene reinvestert til kravet, og MIR (`MODIR` i Excel).
  - Et tekstspørsmål om hvorfor MIR er lavere enn IR (reinvesteringsrenten), og når den er nyttig (flere internrenter).
  - Salget ligger på to nivåer, som i LF. MIR ligger alltid mellom kravet og internrenten.
  - Gjenskaper 1 480 000, 1 980 000, 840 003, 24,4 %, 2 250 895, 1 957 300, 2 277 000, 8 465 195 og 20,61 %.
- `k4-lisens-egenproduksjon` (kap. 4 oppg. 11):
  - Spørsmål: nåverdien av royalty med lisens, kontantstrøm, NNV og internrente for egenproduksjon (maskin, arbeidskapital som frigjøres, økte faste kostnader), og hvor mye mer egenproduksjon er verdt (negativt hvis lisens er best).
  - Et spørsmål om hvor mye NNV endres når prisene revideres med de samme mengdene. Løsningen viser at lisensen bare endres med royaltyandelen.
  - Et tekstspørsmål om forhold utenom tallene (risiko, kapital, kompetanse, tidshorisont).
  - Egenproduksjon er best i omtrent halvparten av frøene.
  - Gjenskaper 1 560 000, 1 320 000, 4 740 980, −4 800 000 / 4 000 000 / 4 200 000 / 4 200 000 / 3 200 000, 6 902 470, 74,64 % og +1 592 559. Prisendringen er utledet fra LFs reviderte salg med samme mengder (+15, +10, 0 og −10 per enhet).
- Koblet inn under temaene «Kontantstrøm, NNV og internrente før skatt» og «Gjensidig utelukkende prosjekter», og under kapittel 4 i teorien og på Øv-siden. De er ikke lagt i prøveeksamenens trekkpott eller prognoseluken, som avgjort for de andre typene fra kapittel-LF. Teorien for kapittel 4 omtalte allerede `MODIR`.

Nye quizspørsmål (242 i alt, 230 før). Kapittel 4 og 6 har nå 20 hver, og kapittel 8 har 22. Alle tall er fra kapittel-LF og regnet på nytt med eget skript. Hvert feil alternativ er en navngitt feil, og riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel.

- Kapittel 4:
  - MIR fra sluttverdien (4.13).
  - Optimal levetid når maskinen erstattes, med nåverdiannuiteten (4.16). Det eldre spørsmålet gjelder når den ikke erstattes.
  - Lån til markedsrente har nåverdi 0, så eierne får hele NNV (4.10).
  - Investeringen ved utskifting med innbytte (4.4).
- Kapittel 6:
  - Kritisk arbeidskapital, som kommer tilbake siste år (6.3).
  - Antall hybler som kan stå tomme (6.7).
  - Nåverdien av to ekstra års utleie (6.7).
  - Kritisk volum i ett enkelt år (6.8).
- Kapittel 8:
  - Overhaling som kostnadsføres direkte (8.6).
  - Arbeidskapital fra balanseposter (8.7).
  - Økt skatt ved nedskriving av salgssummen (8.5).
  - Hva restverdi og arbeidskapital gjør med NNV etter skatt (8.5).

Versjonsnummeret er økt til `?v=24`.

Kontroller i `e2e.js` (49 nye, 2 endret):

- Alle fasitsvar godtas i 320 og 390 px for tre frø per type, uten sidelengs rulling med løsningene åpne.
- MIR ligger mellom kravet og IR i 200 frø, internrenten godtas ikke som MIR, og løsningen viser `MODIR`.
- Både lisens og egenproduksjon er best i en god del av frøene, og feil fortegn på forskjellen gir beskjed.
- Begge typene står i teorien, på Øv-siden og under temaene, og ikke i prøveeksamenen.
- De tolv nye quizspørsmålene: antall, riktig svar på alle fire plassene, repetisjon, forklaring, 320 px og uendrede id-er.
- Endret: antall generatorer (43 → 45) og meldingen i kontrollen fra bølge 19.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 242 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar), `tools/e2e.js` 737 bestått.

Avgjort av eier etter bølgen: modifisert internrente og lisens eller egenproduksjon holdes utenfor prøveeksamenens trekkpott, som de andre typene fra kapittel-LF (a). Ingen kodeendring trengtes.

## Bølge 23: quiz for kapittel 10 og 11 (ferdig)

Meldingen hadde punkt 1 byttet ut med «fire nye quizspørsmål i kapittel 10 og 11», som foreslått etter bølge 22. Ingen funn fra bruk er meldt.

Nye quizspørsmål (250 i alt, 242 før). Kapittel 10 har nå 21 og kapittel 11 22. Alle tall er regnet med et eget skript. Hvert feil alternativ er en navngitt feil, og forklaringen sier hvilken. Riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel. De nye spørsmålene tar for seg deler av stoffet som de eldre ikke dekket.

- Kapittel 10:
  - Årlig standardavvik fra daglig, 1,5 % · √252 = 23,81 % (feil: ganget med 252, 365 kalenderdager, ingen omregning). Fra forelesningen.
  - Halvsterk markedseffisiens (feil: svak, sterk, og at innsidegevinst betyr at markedet er ineffisient). Fra forelesningen.
  - Minimum-varians-porteføljen med negativ kovarians, 15,2 % i A (feil: kovariansen glemt, standardavvik i stedet for varians, andelen i B). Kapittel-LF 10.4.
  - Empirisk standardavvik med n − 1, 14,00 % (feil: delt på n, variansen, roten av summen uten å dele). Kapittel-LF 11.1.
- Kapittel 11:
  - Resultat per aksje med 70 % lånefinansiering av en utvidelse, 2,17 (feil: renter på det gamle lånet glemt, nye aksjer glemt, utvidelsen finansiert med aksjer). Kapittel-LF 11.7.
  - Over- eller underpriset etter markedslinjen: kravet er 12 %, aksjen ventes å gi 14 % og er underpriset (feil: retningen snudd, beta ganget med markedsavkastningen, risikofri rente glemt). Kapittel-LF 11.4.
  - Hvorfor kapitalverdimodellen passer dårlig for en eier som har alt i én bedrift: den bærer også usystematisk risiko (småbedriftspremie). Fra forelesningen.
  - Avkastningskrav etter prosjektets egen beta, 16,2 % (feil: selskapets krav på 13 %, risikofri rente glemt, beta ganget med markedsavkastningen). Kapittel-LF 11.5.

Versjonsnummeret er økt til `?v=25`.

Kontroller i `e2e.js` (14 nye):

- Antall spørsmål i kapittel 10 og 11, og at alle åtte nye finnes.
- Riktig svar står på alle fire plassene i hvert kapittel.
- Hvert tall i et feil alternativ er forklart, også i alternativer som begynner med tekst («Overpriset – kravet er 15,5 %»). Kontrollen fra bølge 17 ser bare på alternativer som begynner med et tall.
- Kapittelrunden tar med alle fire som venter i kapitlet.
- Repetisjonsrunden har alle åtte, og riktig svar gir forklaring og tømmer repetisjonen.
- Feil svar gir forklaring og holder spørsmålet i repetisjonen.
- Ingen sidelengs rulling i 320 px, og quiz-id-ene er uendret.

Første kjøring feilet på ett av søkemønstrene i testen: siden gjør mellomrommet foran «%» om til hardt mellomrom. Mønsteret er rettet, ikke dataene.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 250 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (129 000 tallsvar, 0 avvik), `tools/e2e.js` 751 bestått.

## Bølge 24: quiz for kapittel 3 og 7 (ferdig)

Meldingen hadde plassholderen «<funn>». Eier valgte da fire nye quizspørsmål i kapittel 3 og 7, som var forslaget etter bølge 23. Ingen funn fra bruk er rettet.

Nye quizspørsmål (258 i alt, 250 før). Kapittel 3 har nå 20 og kapittel 7 23. Alle tall er fra kapittel-LF eller forelesningen og er regnet på nytt med et eget skript. Hvert feil alternativ er en navngitt feil, og riktig svar står på hver av de fire plassene i de nye spørsmålene i hvert kapittel.

- Kapittel 3:
  - Evigvarende annuitet med vekst, 637 500 (feil: veksten glemt, delt på veksten, første betaling vokst ett år for mye). Kapittel-LF 3.10c.
  - To betalinger flyttet til år 3, 178 967 (feil: summert uten renter, verdien i år 0, diskontert ett år for mye). Kapittel-LF 3.3.
  - Forskuddsannuitet fra nåverdi, 26 858 (feil: etterskudd, uten renter, ganget med 1,05 i stedet for delt). Kapittel-LF 3.7e.
  - Årlig sparebeløp for å nå en sluttverdi, 54 292 (feil: uten renter, sluttverdien behandlet som nåverdi, forskudd). Kapittel-LF 3.8b.
- Kapittel 7:
  - Effektiv årsrente for kontantrabatt, 27,43 % (feil: ingen rentesrente, 2 % i stedet for 2/98, perioderenten). Kapittel-LF 7.1c. Det eldre spørsmålet spør bare om perioderenten.
  - Effektiv rente med etablerings- og termingebyr, 10,01 % (feil: nominell rente, termingebyrene glemt, etableringsgebyret glemt). Kapittel-LF 7.1a–b.
  - Overkurs når markedsrenten faller, 28 259 (feil: underkursen ved 6 %, 1 % av lånet i fem år, hele innfrielsesbeløpet). Forelesningens eksempel 7-6.
  - Restgjeld på et annuitetslån etter tre kvartaler, 165 464 (feil: serielån, terminene summert uten diskontering, diskontert med ny markedsrente). Kapittel-LF 7.10.

Versjonsnummeret er økt til `?v=26`.

Kontroller i `e2e.js` (14 nye, de samme som i bølge 23): antall og at alle åtte finnes, riktig svar på alle fire plassene, hvert tall i feil alternativer forklart, kapittelrunde og repetisjon, forklaring ved riktig og feil svar, 320 px og uendrede quiz-id-er.

Første kjøring feilet på ett søkemønster i testen (hardt mellomrom foran «dager»), som i bølge 23. Mønsteret er rettet, ikke dataene.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `tools/e2e.js` 765 bestått.

Avgjort av eier etter bølgen: kontantrabatten regnes med 360 dager, som i kapittel-LF 7.1c (a). Ingen kodeendring trengtes.

## Bølge 25: Excel-arbeidsbøker per kapittel (ferdig)

Ønske fra eier: ett felles Excel-ark (eller ett per kapittel) med alle eksamensoppgaver og relevante oppgaver for hvert kapittel i boka. Oppgavene skal være slik de ble gitt på eksamen, med samme struktur og utseende gjennom hele arket, og med fasit og løsningsforslag.

Laget av `tools/excel.py`, fra de samme dataene som siden bruker. Ingen endring i siden, så versjonsnummeret er uendret.

- `excel/OKAD221_oppgaver.xlsx`: fanen «Oversikt» (med lenker) og én fane per kapittel, «Kap 1» til «Kap 13». Hver fane har tre deler:
  - **Eksamensoppgaver:** hele oppgaven med ordrett tekst. Tabellene er lagt inn som tall i celler, og hvert delspørsmål har en gul celle til eget svar.
  - **Delspørsmål i oppgaver under andre kapitler:** liste med lenke til fanen der oppgaven står.
  - **Kapitteloppgaver i læreboka:** fra kapittel-LF, med oppgavetype og tall. Kildene har bare løsningsforslaget, så teksten er ikke ordrett, og det står i fanen.
- `excel/OKAD221_fasit.xlsx`: samme faner og rekkefølge. Delspørsmålet står først, så svaret, løsningen med tabeller og kilden («Løsningsforslaget» eller «Løsningsforslaget og egen utregning»). Kapitteloppgavene har oppbygging og sluttsvar. Fanen «Merknader» har merknadene om feil og avvik i løsningsforslagene, per eksamenssett.
- Hver oppgave står samlet under kapitlet der tyngden ligger, så eksamensteksten ikke deles opp:
  - kapittel 3: 1
  - kapittel 4: 16
  - kapittel 7: 6
  - kapittel 8: 10
  - kapittel 10: 7
- Oppgavene om WACC og nåverdi etter skatt står under kapittel 8, og kapittel 11 viser til dem. Kapittel 1 har verken eksamensoppgaver eller kapitteloppgaver med løsning i kildene.
- Utforming: Arial, samme oppbygging for hver oppgave og en farget linje med eksamen, oppgavenummer, vekt og tittel. Tabellene har grå overskriftsrad og dobbel strek under sumrader, som på siden. Liggende utskrift, tilpasset sidebredden.

Kontroll:
- Hvert ord i oppgavetekstene og delspørsmålene står i oppgavefilen, og hvert ord i svarene og løsningene står i fasitfilen.
- Oppgavefilen har ingen svar eller løsninger.
- Begge filene er gjort om til PDF med LibreOffice og sett gjennom.
- Tallene i fasiten er de samme som i eksamensdataene, som ble kontrollert i bølge 4 og senere. De er satt inn som verdier fra løsningsforslagene, ikke som formler.

## Bølge 26: nyeste eksamen først, og Excel-filene på siden (ferdig)

Ønske fra eier: nyeste eksamen skal stå først i arbeidsbøkene, og Excel-filene skal kunne lastes ned fra siden der det passer.

- Arbeidsbøkene viser nå eksamenssettene fra 2025 og bakover. Det gjelder oppgavene i hver kapittelfane, listen over delspørsmål og fanen «Merknader».
- `tools/excel.py` lager også `js/data/excel.js`, med filstørrelsene, hva hver kapittelfane inneholder og hvilken fane hver oppgave står i. Siden henter alt fra den, så lenkene og antallene alltid stemmer med filene.
- Lenkene på siden:
  - **Tidligere eksamener:** en boks øverst som forklarer hva filene inneholder, med knappene «Last ned oppgavene» og «Last ned fasit», begge med filstørrelse. Den sier også at filene passer best på PC.
  - **Hvert eksamenssett:** under hver oppgave står hvilken fane den ligger i, for eksempel «I Excel: fanen «Kap 8» i oppgavefilen og fasiten», med vanlige lenker.
  - **Teori, «Øv på kapitlet»:** hva fanen for kapitlet inneholder (eksamensoppgaver, henvisninger og kapitteloppgaver), med de samme to knappene. Kapittel 1 har ingen lenke, fordi fanen er tom.
- Når noe går galt: lenkene har `download`, så filen lastes ned i stedet for å åpnes i nettleseren. Er `excel.js` blokkert eller tom, vises ingen Excel-lenker, og resten av siden virker. «kB» står med hardt mellomrom, så det ikke brytes fra tallet.
- Versjonsnummeret er økt til `?v=27`.

Kontroller i `e2e.js` (21 nye):

- I 320 og 1200 px:
  - Begge knappene finnes på Tidligere eksamener, med filstørrelse.
  - Hver oppgave i 2025 viser fanen sin.
  - Teorien for kapittel 4 og 13 viser innholdet i fanen.
  - Kapittel 1 har ingen lenke.
  - Ingen sidelengs rulling.
- Knappene er store nok å trykke på i 320 px.
- Filene svarer på serveren, er xlsx (zip) og er like store som oppgitt, og et klikk gir nedlasting med riktig filnavn.
- Alle 40 oppgaver står i en fane.
- Siden virker uten datafilen.
- Kapittel 4 i arbeidsboka har nyeste eksamen først.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `tools/e2e.js` 786 bestått.

## Bølge 27: kapittelmerke, pensum per deloppgave, Øv-meny og kalkulatorene (ferdig)

Ønsker fra eier:
- et merke til venstre for «a)» i Excel når deloppgaven også bygger på et annet kapittel
- vurdere det samme på siden
- Øv-lenkene i prognosen som nedtrekksmeny
- kalkulatorene mer synlige
- om noen oppgaver i Excel krever at man lager grafer selv

- **Excel:** kolonne A er satt av til et oransje merke, for eksempel «+ kap 2» eller «+ kap 10, 11», til venstre for bokstaven. Merket viser kapitlene deloppgaven bygger på utenom fanens eget. 50 deloppgaver er merket i hver fil, flest i kapittel 4 («+ kap 2» for kontantstrøm, «+ kap 6» for kritiske verdier) og i kapittel 8 («+ kap 11» for WACC). Forklaringen står i Oversikt-fanen. Resten av oppsettet er flyttet én kolonne til høyre.
- **Eksamenssidene:** siden har ingen «egen» kapittelfane å regne fra, så hver deloppgave viser alle kapitlene den bygger på, for eksempel «Pensum: kap. 2 og kap. 4», med lenker til teorien. Det gjelder alle 143 deloppgaver.
- **Eksamensanalyse:** Øv-lenkene under hver prognose og joker ligger i en lukket nedtrekksmeny, «Øv på oppgavetypene (5)», som åpner en liste med store trykkflater. Den bruker `details`, så den virker med tastatur og uten egen kode, og den skyver innholdet ned i stedet for å legge seg over.
- **Kalkulatorer:** står nå i toppmenyen på PC. På mobil ligger Kalkulator i raden under Teori (Teori · Formler · Quiz · Kalkulator), og Teori er markert i bunnmenyen. Lenkene på forsiden og i bunnteksten er som før.
- **Grafer:** ingen eksamensoppgave 2016–2025 ber om graf eller figur. Eneste kapitteloppgave med figur er 6.1 (stjernediagram). Kolonnene til høyre for oppgavene er tomme i alle faner, så det er plass til grafer der.
- Versjonsnummeret er økt til `?v=28`.

Kontroller i `e2e.js` (13 nye, 2 endret):

- Kalkulatorer står i toppmenyen og markeres.
- Hver prognose og joker har en lukket meny med de samme lenkene som før, og ingen løse «Øv:»-linjer.
- Menyen åpnes med tastaturet, og lenken i den åpner oppgavetypen.
- Menyene gir ingen sidelengs rulling i 320 px og har store nok knapper.
- Kalkulator ligger i raden under Teori på mobil, uten sidelengs rulling.
- Alle 143 deloppgaver viser riktige kapitler uten sidelengs rulling. 2016 1a viser «kap. 2 og kap. 4», og kapittellenken åpner teorien.
- Excel har 50 merker i begge filene, til venstre for bokstaven.
- Endret: raden under Teori har fire lenker, og kontrollen fra bølge 26 leser oppgavetittelen i den nye kolonnen.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `tools/e2e.js` 799 bestått.

Avgjort av eier etter bølgen: «Pensum»-linjen står på alle deloppgaver, også dem med ett kapittel (1a). Oppgavene om WACC og nåverdi etter skatt blir stående under kapittel 8, med merke og henvisning fra kapittel 11 (2a). Ingen kodeendring trengtes.

## Bølge 28: eksamensboka (ferdig)

Ønske fra eier: se på «Mal for investering og finansiering.xlsx» i Drive og utred hvordan den kan legges til fasitfilen, for å lage det beste Excel-arket å ha med på eksamen. Etter utredningen valgte eier en egen, tredje fil.

Hva utredningen fant i malen fra Drive:

- Den er god som idé (inndata øverst, formler under), og to av eksemplene i den er eksamen 2024 oppgave 2 og 4 med riktige svar.
- Den kan ikke limes rett inn: 18 skjermbilder (1,9 MB av 2 MB), en lenke til en annen persons fil, `#REF!` i sammenligningen av to prosjekter, en formel for minimum varians som bare gjelder når kovariansen er 0, effektiv rente låst til 12 terminer og kontantrabatt låst til 360 dager. Én del er merket som utestet av den som laget den.
- Ingenting er kopiert fra filen. Malene er skrevet på nytt i `tools/excel_mal.py`.

Hva som er laget:

- **`excel/OKAD221_eksamen.xlsx`** (203 kB, 24 faner), laget av `tools/excel.py`. Oppgave- og fasitfilen er uendret.
- **Start:** slik bruker du boka (seks steg), og tabellen «Finn riktig mal» med oppgavetypene fra prognosen for 2026, sortert etter sannsynlighet, med lenke til malen. Nederst står hva malene ikke dekker.
- **Sju malfaner** med blå celler for inndata, grønne for forslag som kan overskrives, og gule for svar. Formlene er vanlige celleformler uten makroer, navn, matriseformler eller lenker ut av boka, og de regner inntil 10 år:
  - Mal WACC og skatt: KVM, WACC, kontantstrøm etter skatt med arbeidskapital, nåverdi av skattebesparelsen ved saldoavskrivning, salgsverdi og saldotabell år for år.
  - Mal Prosjekt: kontantstrøm før skatt, nåverdi, internrente, tilbakebetalingstid, kritiske verdier, og sammenligning av inntil tre prosjekter med avkastningskravet som gir lik nåverdi.
  - Mal Portefølje: forventning, standardavvik, kovarians og korrelasjon fra utfall eller kurser, portefølje av to og tre aksjer, minimum varians (gjelder også når kovariansen ikke er 0), risikofri plassering, beta og KVM.
  - Mal Obligasjon: spotrenter fra nullkupongobligasjoner, terminrenter, kurs, durasjon, avkastning til forfall og ny kurs ved renteendring.
  - Mal Lån: annuitetslån med gebyrer og effektiv rente, restgjeld og endringer underveis, nominell og effektiv rente, realrente etter skatt, kassekreditt, leverandørkreditt, serielån, avdragsfritt lån og effektiv rente for en fri betalingsrekke.
  - Mal Levetid: nåverdi og nåverdiannuitet for hver mulig levetid, optimal levetid og utskiftingstid.
  - Mal Rente: sluttverdi og nåverdi av ett beløp, like beløp hver periode, evigvarende og voksende beløp, og ujevn kontantstrøm.
- Hver mal åpnes med tallene fra en gammel eksamensoppgave, og linjen øverst sier hvilken og hva fasiten er. Brukeren ser dermed at malen gir fasitsvaret før egne tall legges inn.
- **Formler:** fellene fra prognosen, og formler, fremgangsmåter, typiske feil og Excel-funksjoner for hvert kapittel, hentet fra teorien på siden.
- **Oversikt, Kap 1–13 og Merknader** er fasiten som før. Under hver eksamensoppgave står en lenke til malen som passer, og hver fane har lenke tilbake til Start.
- Formlenes resultater er lagret i filen (regnet ut med LibreOffice), så tallene vises i forhåndsvisning og i beskyttet visning. Excel regner alt på nytt når boka åpnes for redigering.
- **På siden:** en egen boks på Tidligere eksamener, «Eksamensboka: maler som regner for deg», med knappen «Last ned eksamensboka» og filstørrelse. Under hver oppgave i eksamenssettene står hvilken mal som passer, for eksempel «Regn den selv i eksamensboka: fanen «Mal WACC og skatt»». Alle 40 oppgaver har minst én mal.
- Når noe går galt: boksen sier at reglene for egne filer må sjekkes, og hva malene ikke dekker. Mangler boka i datafilen (eldre fil i mellomlageret), vises verken boksen eller mal-lenkene, og de to andre filene vises som før. I malene gir tomme deler tomme svar i stedet for feilverdier. Minimum varians utenfor 0–100 % får en forklaring om shortsalg ved siden av.
- Versjonsnummeret er økt til `?v=29`.

Ny kontroll, `tools/excel_check.py`: 30 eksempler fra eksamenssettene 2017–2025 og kapittel-LF legges inn i malene, LibreOffice regner ut formlene, og 191 tall sammenlignes med fasiten. Deretter kontrolleres de 64 tallene som ligger lagret i filen som lastes ned. 0 avvik. Kontrollen fant underveis at 2025 oppgave 4 har forventet avkastning 7,53 % for aksje A (løsningsforslaget runder til 7,5 %), og at løsningsforslaget for avdragsfritt lån i 2019 regner uten termingebyr.

Kontroller i `e2e.js` (28 nye):

- I 320 og 1200 px:
  - Knappen for eksamensboka finnes på Tidligere eksamener, med filstørrelse, og er stor nok å trykke på.
  - Teksten sier hvor mange maler boka har, hva den ikke dekker, og at reglene må sjekkes.
  - Oppgaver og fasit ligger der som før, også på teorisidene.
  - Hver oppgave i 2025 viser hvilken mal som passer.
  - Ingen sidelengs rulling.
- Filen svarer på serveren, er xlsx og er like stor som oppgitt, og et klikk gir nedlasting med riktig filnavn.
- Alle 40 oppgaver har minst én mal som finnes i boka.
- Siden virker med en datafil uten boka.
- Boka har Start, sju maler, Formler og de 13 kapittelfanene. Alle lenkene peker til en fane som finnes, og hver fane har lenke tilbake til Start.
- Alle formlene i malene har lagret verdi, ingen celle viser feilverdi, og tekst som begynner med likhetstegn, er ikke blitt til formler. Denne kontrollen fant en celle i Formler-fanen som viste `#N/A`.
- Boka har ingen bilder, makroer eller lenker til andre filer.
- `tools/excel_check.py` går uten avvik.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål med unike id-er), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `python3 tools/excel_check.py` OK (30 eksempler, 255 kontrolltall, 0 avvik), `tools/e2e.js` 827 bestått.

## Bølge 29: «Kjenn igjen oppgaven» (ferdig)

Ønske fra eier: en quiz for å kjenne igjen de forskjellige oppgavetypene, basert bare på den informasjonen man får på eksamen.

Hva quizen er:

- En egen quiz på `#/kjenn`, under Quiz i menyen. Den viser eksamenstekst ordrett, uten oppgavetittel, kapittel, pensumlinje eller redaksjonelle merknader, og uten oppgavenummer og vekt.
- **Hele oppgaver (36):** innledningen til en eksamensoppgave uten delspørsmålene. Spørsmålet er «Hvilken oppgavetype er dette?», med fire av sju typer: ett prosjekt før skatt, to alternativer, WACC og nåverdi etter skatt, obligasjoner, lån, aksjer og portefølje, økonomisk levetid. De to typene som oftest forveksles med den riktige, er alltid blant svarene.
- **Delspørsmål (122):** ett delspørsmål slik det er formulert, med oppgaveteksten det hører til i en nedtrekksboks over. Spørsmålet er «Hva ber delspørsmålet deg om å gjøre?». Svarene er fremgangsmåter, for eksempel «Finn internrenten av differansen mellom de to kontantstrømmene». Det er 48 slike grep, og 32 vanlige feilgrep som bare er svaralternativer, for eksempel «Velg alternativet med høyest internrente».
- **Etter svaret:** ordene som avslører svaret, markeres med gul tusj i teksten. Forklaringen sier hvordan typen eller grepet kjennes igjen, hvordan du starter eller gjør det, hvilken fane og del i eksamensboka som passer, og hvilket eksamenssett teksten er hentet fra (åpnes i ny fane, så runden ikke går tapt). Ved feil svar står det også hva det valgte svaret passer til, eller hvorfor det alltid er feil.
- **Runder:** ti spørsmål. Blandet runde har tre hele oppgaver av ulik type og sju delspørsmål. Rundene med bare hele oppgaver eller bare delspørsmål har høyst to av samme type eller grep. Feil svar kommer igjen i de neste rundene, høyst fem per runde, til de er besvart riktig, og kan repeteres for seg.
- **Kjennetegnene samlet:** startsiden har en oppslagsdel per oppgavetype: hva typen kjennes på, hvordan du starter, hvilken mal, og for hvert grep «Når oppgaven …» med fremgangsmåten.
- Lenker inn: fra Quiz, forsiden («Slå opp»), Tidligere eksamener og repetisjonslisten.
- 21 av de 143 delspørsmålene er ikke med: de som spør om flere ting på én gang (for eksempel 2021 1a), de som bare gir mening sammen med et annet delspørsmål (2018 3c), 2023 2f der løsningsforslaget motsier seg selv, og noen som er nesten ordrett like et annet spørsmål («Beregn WACC», «Beregn nåverdi etter skatt») eller ikke passer rent i ett grep. 2019 2, 2017 1 og 2025 3 har ingen felles innledning og er bare med som delspørsmål. 2016 2 passer i to typer og er bare med som delspørsmål.

Hvordan den er bygget:

- `js/data/kjenn.js` har merkingen: `typer`, `oppgaver` (oppgave → type), `grep` og `deler` (delspørsmål → grep). Tekstene hentes fra eksamensdataene, så quizen viser alltid det samme som eksamenssidene.
- Fremdriften ligger i `kj` i den lagrede tilstanden (antall svar og riktige for hver del, og repetisjonslisten). Den er med når fremdriften flyttes mellom enheter, slås sammen idempotent, og renses ved innlesing.
- Når noe går galt: mangler datafilen, vises ingen lenker til quizen, og siden forklarer at spørsmålene ikke ble lastet og tilbyr å laste på nytt. Lagret repetisjon slettes ikke da. Ugyldig lagret fremdrift ryddes. Ukjent runde i adressen gir en forklaring og en vei tilbake. Et signalord som ikke kan tolkes av nettleseren, gir bare manglende markering.
- Versjonsnummeret er økt til `?v=30`.

Kontroll i `check.js`: merkingen peker på oppgaver, delspørsmål, typer og grep som finnes. Hver hel oppgave har minst to signalord for typen sin i teksten, og hvert delspørsmål minst ett. Hvert grep har minst tre gyldige feilsvar, og hvert feilgrep har en forklaring og er i bruk.

Kontroller i `e2e.js` (51 nye):

- Startsiden i 320 og 1200 px: blandet runde, de to delene med antall, kjennetegnene per type, hvert grep i oversikten, ingen sidelengs rulling med alt åpent, riktig menypunkt markert, lenker fra Quiz, forsiden og Tidligere eksamener, og ukjent runde.
- Alle 158 spørsmålene ett for ett i 320 px: fire ulike svar med ett riktig, feilsvarene er de som er merket, ingen tittel, kapittel eller merknad i teksten, riktig spørsmålstekst, signalord markert, forklaring med kjennetegn, fremgangsmåte, mal og lenke, og ingen sidelengs rulling før eller etter svar.
- Feil svar på 50 spørsmål (ett per grep og to hele oppgaver): forklaringen siterer det valgte svaret og sier hva det passer til eller hvorfor det er feil, telleren øker, og spørsmålet blir stående i repetisjonen.
- Resultatsiden, startsiden, forsiden og repetisjonslisten viser det som venter.
- Flytting: forhåndsvisning, sammenslåing, samme fil to ganger, ukjente spørsmål og ugyldige tall i filen.
- Ødelagt lagring ryddes.
- Rundene: tre pluss sju i blandet runde, høyst to av samme type eller grep, høyst fem repetisjoner.
- Tastatur: Enter på et svar og videre, med fokus øverst i neste spørsmål.
- Kontrast på markeringen i mørkt tema.
- Uten datafilen: ingen lenker, forklaring på siden, repetisjonen blir stående.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål, gyldig merking av 36 hele oppgaver og 122 delspørsmål), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `tools/e2e.js` 878 bestått.

## Bølge 30: gjennomgang av «Kjenn igjen oppgaven» og eksamensboka (ferdig)

Meldingen for bølgen hadde plassholderen «<funn>» stående. Eier valgte at Claude skulle lete selv. Alle 158 spørsmål er lest med riktig svar, feilsvar, signalord og forklaring, quizen er brukt i nettleser på mobilbredde, og malene i eksamensboka er regnet ut tomme, delvis utfylt og med tall utenfor det de er bygget for.

Funn i «Kjenn igjen oppgaven», og hva som er gjort:

- **Lenken til eksamenssettet havnet øverst i settet.** Forklaringen sier «Hentet fra eksamen 2023, oppgave 4c, der fasit og løsning står», men lenken åpnet toppen av siden, og oppgaven måtte letes frem. Nå går lenken rett til oppgaven eller deloppgaven (`#/eksamen/2023/4c`): den står øverst på skjermen under topplinjen, har en strek i margen og fokus, og fasiten er fortsatt lukket. Det samme gjelder lenkene på resultatsiden. Peker en lenke på en oppgave som ikke finnes, sier siden fra og viser hele settet.
- **Feilsvaret «Trekk avskrivningene fra i kontantstrømmen hvert år, og regn skatt av resten» (nåverdi etter skatt) kunne forsvares.** Lest som «skattegrunnlaget er kontantstrøm minus avskrivning» er det en gyldig måte å regne skatten på år for år. Det er skrevet om til «Regn nåverdien av årsresultatet etter skatt, der avskrivningene er trukket fra som en kostnad», som alltid er feil.
- **Feilsvaret «Regn gebyrene om til prosent av lånet, og legg dem til den nominelle renten» kunne forsvares for kassekreditt (2019 oppgave 2d).** Provisjonen i prosent av trukket beløp lagt til renten per kvartal er nettopp mellomregningen i løsningen. Det er tatt ut for kassekreditt og erstattet med «Legg sammen rente og provisjon, del på hele kredittrammen, og regn om til år», som er en vanlig feil. For effektiv rente på lån står det gamle feilsvaret som før.
- **Oppgaveteksten var lukket der den trengs.** I 2019 oppgave 3c (kovarians med markedsporteføljen) står beta og markedets standardavvik bare i oppgaveteksten, som er over 700 tegn og derfor var lukket. Uten den kan ikke «snu formelen for beta» skilles fra «regn kovariansen fra utfallene». Koden hadde en bryter for dette (`vis`) som ingen grep brukte. Den er satt for dette grepet og forklart i `js/data/kjenn.js`.
- Ikke funnet: feil riktig svar, signalord som ikke treffer teksten, eller avvik fra kildene. Skrivefeilene i oppgavetekstene («totalavlastningskrav», «år. år», «Fire eksempel» og flere) står slik i eksamenssettene og er beholdt, siden teksten skal være ordrett.

Funn i eksamensboka, og hva som er gjort:

- **Feilverdier i tomme deler.** Bølge 28 sa at tomme deler gir tomme svar. Det stemte for tre av sju maler. En tom «Mal Lån» viste `#DIV/0!` i 44 celler, «Mal WACC og skatt» i 9, «Mal Levetid» i 3 og «Mal Rente» i 1. Det samme skjedde når bare én del var fylt ut, for eksempel bare kassekreditt eller bare del F i «Mal Lån». 21 formler er sikret. Tomme deler gir nå 0 eller tomt svar, og konklusjonen i «Mal WACC og skatt» står tom til det finnes en nåverdi (den sa «Lønnsomt» ved nåverdi 0).
- **Gale svar uten varsel utenfor grensene.** Malene regner 10 år, og tabellene for serielån og fri betalingsrekke har 60 terminer. Med levetid 12 år regnet «Mal WACC og skatt» og «Mal Prosjekt» bare 10 år og tok aldri med salgsverdi og frigjort arbeidskapital. En obligasjon med 12 års løpetid fikk kurs 184 i stedet for 523, fordi pålydende aldri kom med. Et serielån med 120 terminer fikk effektiv rente −14,7 %. Nå står det en advarsel i rød tekst ved inndataene og ved svarene, og effektiv rente i del E og F i «Mal Lån» vises ikke når tabellen er for kort. Et boliglån over 20 år i del A regnes som før. Del E, som foreslår det samme lånet som serielån, sier da at den ikke regner så langt.
- Advarselen om at sannsynlighetene skal summere til 1, vises ikke lenger i en helt tom fane.
- «Start» sier nå at malene regner høyst 10 år (60 terminer i del E og F), at rød tekst er en advarsel, og at et tomt svar betyr at inndata mangler.
- Tallene i malene er uendret for alle gyldige inndata: de 30 eksemplene fra bølge 28 gir de samme 255 kontrolltallene.

Kontroller:

- `tools/excel_check.py` kontrollerer nå også at ingen fane viser feilverdi, verken tom eller med et hvilket som helst av eksemplene i (før: bare det første eksempelet i hver fane), at alle advarsler er tomme for gyldige inndata, og at sju tilfeller utenfor grensene (`VARSLER` i `tools/excel_mal.py`) gir advarsel. To nye eksempler i `CASES`: bare del A i «Mal WACC og skatt» (2022 oppgave 4a, WACC 10,004 %) og bare kassekreditt i «Mal Lån» (2019 oppgave 2d), begge i en ellers tom fane.
- `tools/e2e.js` har 40 nye kontroller: lenken til oppgaven i 320, 390 og 1200 px (plassering, fokus, strek, lukket fasit, ny lenke i samme sett, hel oppgave, oppgave som ikke finnes, settet uten oppgave i lenken), alle 158 lenker fra quizen, ny fane uten at runden går tapt, resultatsiden, åpen oppgavetekst for 2019 oppgave 3c og lukket for 2025 oppgave 5a, de to feilsvarene, og eksamensboka (advarslene finnes, ingen vises med eksempeltallene, Start forklarer dem).
- Versjonsnummeret er økt til `?v=31`.

Observert, ikke endret: lastes siden på nytt midt i en runde, eller brukes tilbake-knappen, starter runden på nytt med nye spørsmål. Svarene som er gitt, og repetisjonslisten er lagret. Det gjelder begge quizene. Se spørsmål til eier i rapporten.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål, gyldig merking av 36 hele oppgaver og 122 delspørsmål, 33 feilgrep), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `python3 tools/excel_check.py` OK (32 eksempler, 263 kontrolltall, 7 tomme faner, 7 tilfeller utenfor grensene, 0 avvik), `tools/e2e.js` 918 bestått.

## Bølge 31: «Feller i teksten» (ferdig)

Ønske fra eier: en del i «Kjenn igjen oppgaven» der man peker ut opplysningene som ikke skal med i kontantstrømmen.

Hva det er:

- En egen runde på `#/kjenn/feller`, tredje valg på startsiden til «Kjenn igjen oppgaven». Den viser en hel oppgavetekst ordrett, uten tittel, kapittel eller merknader. Opplysningene som kan merkes, har prikket grønn strek. Du merker dem som ikke skal inn som beløp i kontantstrømmen, og trykker på Sjekk under teksten.
- **13 tekster** fra eksamen 2016–2025: 2025 oppgave 1 og 5, 2024 oppgave 1 og 4, 2023 oppgave 4, 2022 oppgave 1, 2021 oppgave 4, 2020 oppgave 4, 2019 oppgave 3, 2018 oppgave 4, 2017 oppgave 2, og 2016 oppgave 2 og 3. Til sammen 66 merkbare opplysninger. 20 er feller, og 46 skal med.
- **Fem typer feller:** sunk cost (utviklingskostnader, en markedsanalyse det er skrevet kontrakt på, det den gamle maskinen kostet), fordelte felleskostnader, avskrivninger, det bedriften har uansett (dagens salg, dagens faste kostnader, lønnen til en som allerede er ansatt), og verdier bedriften ikke får betalt for (anlegget som grunneieren overtar gratis i 2017).
- **Fem typer som skal med**, og som er der for at det ikke skal lønne seg å merke alt: alternativkostnad (tapt leie), virkning på andre produkter, merkostnad, arbeidskapital, og investering og salgsverdi.
- **Etter svaret:** fasiten er markert i teksten med gul tusj. Det du merket riktig, er strøket ut. En felle du overså, og en opplysning du merket som skal med, får egen merknad i teksten. Under står hver felle sitert, med typen og forklaringen for akkurat den opplysningen, med tall fra løsningsforslaget. «Skal med» viser det du merket feil, og alltid alternativkostnader og virkninger på andre produkter, fordi de lett utelates. Nederst står malen i eksamensboka og lenke rett til oppgaven i ny fane.
- **Riktig** betyr at alle fellene er merket, og ingenting annet. Feil svar kommer igjen i senere runder til det er riktig, som resten av quizen.
- **Runder:** fem tekster, fordi hver tekst er en hel oppgave. Høyst tre er repetisjon. Venter nesten alle på repetisjon, fylles runden opp med flere av dem. Blandet runde tar ikke med disse lange tekstene. «Repeter» tar med alt som venter.
- **Kjennetegnene samlet** har fått en del om fellene: regelen for hver type, og hvilke ord i teksten den kjennes på.

Når noe går galt:

- Tomt svar rettes ikke. Siden sier at teksten har minst én opplysning som ikke skal med, og flytter fokus til den første opplysningen.
- En tekst der et utdrag ikke finnes nøyaktig én gang i oppgaveteksten (for eksempel etter en endring i eksamensdataene), tas ikke med i runden. `check.js` sier fra.
- Mangler merkingen for feller i datafilen (eldre fil i mellomlageret), vises startsiden som før, og lenken til runden gir en forklaring og en vei tilbake.
- Fremdrift lagret før denne bølgen leses uten feil. Svarene på fellene telles for seg, er med når fremdriften flyttes, og slås sammen idempotent.
- Hver opplysning er en avkrysningsboks med teksten som etikett, så den virker med tastatur (mellomrom merker) og skjermleser. I 320 px er hver opplysning minst 24 px høy å trykke på. Linjeavstanden i teksten er økt for det.

Valg jeg har tatt i fasiten, som eier bør vite om:

- Et beløp som bare brukes til å regne ut en endring («Faste kostnader i dag er 500 000 årlig»), regnes som noe som ikke skal med. Opplysningen om det nye nivået («vil øke til 1 000 000 årlig») skal med, og forklaringen sier at det er økningen som går inn. Hjelpeteksten over teksten sier dette.
- I 2024 oppgave 4 og 2016 oppgave 3 står hele det fordelte beløpet først, og så andelen prosjektet skaper. Bare opplysningen om andelen kan merkes (skal med), fordi «skal med eller ikke» ikke har ett svar for hele beløpet.
- I 2025 oppgave 5 regnes tapt salg av det eksisterende produktet som noe som skal med. Løsningsforslaget har det ikke med, men det bygger på en annen variant av oppgaven (se merknaden i eksamenssettet). Forklaringen sier dette.
- Skattesats, saldosats og avkastningskrav kan ikke merkes. De er ikke beløp i kontantstrømmen, men de er heller ikke feller.

Hvordan det er bygget:

- `js/data/kjenn.js` har `fellerTyper` (navn, regel, ord i teksten, og om typen er en felle) og `feller` (for hver oppgave: ordrette utdrag med type og forklaring). Teksten hentes fra eksamensdataene, så runden viser det samme som eksamenssiden.
- Fremdriften ligger i `kj.f` ved siden av `kj.t` og `kj.d`, og repetisjonen i samme liste med id-er som `f:2025-5`.
- Versjonsnummeret er økt til `?v=32`.

Feil funnet underveis: den første fulle testkjøringen stoppet fordi en linje i rundeoppsettet var satt inn mellom en `if` og dens `else`. Da fikk rundene «Hele oppgaver», «Delspørsmål» og «Feller i teksten» blandet innhold. Feilen var i denne bølgens egen kode og kom aldri ut. Kontrollen av rundenes sammensetning fra bølge 29 og den nye for fellene dekker den.

Kontroll i `check.js`: hvert utdrag finnes nøyaktig én gang i ett avsnitt eller én tabellcelle, utdragene overlapper ikke, typen finnes og har navn, regel og ord, hver opplysning har forklaring, hver tekst har minst én felle og minst to opplysninger som skal med, og hver type er i bruk.

Kontroller i `e2e.js` (34 nye):

- Startsiden i 320 og 1200 px: raden med antall tekster, oversikten over typene, og at en runde har fem tekster med spørsmålet over teksten.
- Alle 13 tekstene én for én i 320 px: hver opplysning ordrett som avkrysningsboks med prikket strek, ingen tittel eller merknad, minst 24 px å trykke på, tomt svar, riktig svar med gul tusj, låst tekst, forklaring per felle, mal og lenke, og ingen sidelengs rulling.
- Feil svar på alle 13: oversette feller, det som ble merket og skal med, telleren, repetisjonen og resultatsiden.
- Rundene: tre repetisjoner og to nye, oppfylling når alt venter, blandet runde uten de lange tekstene, og ekte trykk på teksten som merker og fjerner merket.
- Flytting av fremdrift, ugyldige tall og ukjente tekster i filen, og fremdrift lagret før bølgen.
- Tastatur med synlig fokus, kontrast i mørkt tema, og siden uten merkingen for feller.

Test etter bølgen: `node tools/check.js 3000` OK (45 generatorer, 258 gyldige quizspørsmål, 13 tekster med 20 feller og 46 opplysninger som skal med, gyldig merking av 36 hele oppgaver og 122 delspørsmål), `node tools/verify.js 1000` OK (217 kontrolltall, 129 000 tallsvar, 0 avvik), `python3 tools/excel_check.py` OK (uendret, 0 avvik), `tools/e2e.js` 952 bestått.

## Åpne punkter

- Fasiten i «Feller i teksten» er satt av Claude ut fra løsningsforslagene, med de fire valgene som står under bølge 31. Den er ikke sett på av en fagperson. Mener eier at en opplysning er merket feil, flyttes den til en annen type i `feller` i `js/data/kjenn.js`, eller tas ut.
- Spørsmål fra bølge 30 som ikke er besvart: om en quizrunde skal overleve at siden lastes på nytt (anbefalt: nei, svarene er lagret), og om malene i eksamensboka skal regne mer enn 10 år (anbefalt: nei, advarselen holder).

- Svaralternativene i «Kjenn igjen oppgaven» er skrevet og merket av Claude ut fra oppgavetekstene og løsningsforslagene. At hvert feilsvar faktisk er feil for hvert delspørsmål, er lest gjennom, men ikke kontrollert av en fagperson. Finner eier et spørsmål der to svar kan forsvares, tas feilsvaret ut av `lik` for det grepet. Bølge 30 fant og rettet to slike ved ny gjennomlesing. Punktet står til en fagperson har sett på dem.

- Eksamensboka er bare regnet ut og kontrollert i LibreOffice. Den er ikke åpnet i Excel. Det må eier teste: at boka åpnes uten advarsel om reparasjon, at tallene i malene er de samme som i linjen øverst, og at Målsøking virker. Etter bølge 30 bør eier også se at tomme deler ikke viser `#DIV/0!`, og at den røde advarselen kommer når levetiden settes til 12 år.
- Om egne Excel-filer er tillatt på eksamen, er ikke kjent. Eier må sjekke eksamensinformasjonen.

- Altmans grenseverdier (1,81 og 2,99) er ikke kontrollert mot læreboka. Beholdt i oppgaveteksten, avgjort av eier.
- Ekte utskrift og flytting mellom fysiske enheter er ikke testet (bare i hodeløs Chromium, A4-PDF).

Lukket i bølge 10: aktivering av installasjonskostnad (følg oppgaveteksten), gjeldsandelen i 12.3 (avgjort), 2025 oppg. 4 og 5b (begge godtas eller vises), Black–Scholes-toleransen (avgjort).

Lukket i bølge 15: factoring med kortere kredittid (rente på forskuddet står i inndataene), durasjon og rentenivå (følger av definisjonen).

Avgjort av eier etter bølge 6: de fire nye typene holdes utenfor prøveeksamenens trekkpott (1a), egenkapitalens internrente godtas innenfor 0,1 prosentpoeng av målsøkingssvaret (2a), og «Vis alle løsninger» før svar legger oppgaven i repetisjonslisten uten å endre treffprosenten (3a). Ingen kodeendring trengtes.

## Neste bølge (forslag)

Den andre utvidelsen av «Kjenn igjen oppgaven» står igjen: spørsmål laget av oppgavegeneratorene, så oppgavetypene som ikke har vært gitt på eksamen (opsjoner, leasing, factoring, kredittpolitikk), også kan øves. Generatorene kan også gi flere tekster til «Feller i teksten» med nye tall, siden de 13 eksamenstekstene kan læres utenat. Meldingen under har tre valg i punkt 1. Stryk de to som ikke gjelder. Står alle tre igjen, spør Claude hva bølgen skal inneholde.

## Melding for neste bølge (kopier inn i ny chat)

```text
Kjør bølge 32 i ØKAD 221-øvingssiden. Les BOLGER.md og README.md først, og følg føringene der (norsk bokmål, utformingsreglene, kontrollspørsmålet for alt nytt, rapportformatet med seks punkter).

Innhold i bølge 32 (behold ett av valgene i punkt 1):
1a. Rett det jeg har funnet i bruk av «Feller i teksten», resten av siden eller eksamensboka (side eller fane, hva jeg gjorde og hva som skjedde): <funn>.
1b. Utvid «Kjenn igjen oppgaven» med spørsmål laget av oppgavegeneratorene, så oppgavetypene som ikke har vært gitt på eksamen (opsjoner, leasing, factoring, kredittpolitikk), også kan øves. Teksten skal være generatorens oppgavetekst uten tittel og hint, og hvert spørsmål skal ha merkede signalord og forklaring som i dag.
1c. Lag flere tekster til «Feller i teksten» med oppgavegeneratorene, så fellene kommer i nye tekster med nye tall og ikke kan læres utenat.
2. Endres merkingen i js/data/kjenn.js: kjør node tools/check.js 3000. Endres malene: legg til et eksempel i CASES (og et tilfelle i VARSLER for en ny grense) i tools/excel_mal.py, kjør python3 tools/excel.py og python3 tools/excel_check.py.
3. Øk versjonsnummeret (?v=) i index.html hvis JS eller CSS endres, oppdater tools/e2e.js og kjør check.js 3000, verify.js 1000 og e2e.js før du rapporterer.

Commit, push og merge når alt er grønt.
```
