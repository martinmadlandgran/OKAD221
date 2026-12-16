# ØKAD 221 – eksamenstrening i investering og finansiering

Statisk øvingsnettside (ren HTML/CSS/JS, ingen byggesteg) for ØKAD 221 ved NLA.
Åpne `index.html` direkte, eller publiser mappen med GitHub Pages.

## Innhold

| Del | Hva |
|---|---|
| Eksamensanalyse | Varmekart tema × år for de ti settene 2016–2025, hyppighet vektet mot de siste årene, og prognose for 2026. Øv-lenkene ligger i en nedtrekksmeny under hver oppgavetype |
| Øvingsoppgaver | 45 generatorer som lager nye tall hver gang, med svarsjekk, hint og løsning steg for steg |
| Repeter | Oppgavene du har bommet på (feil første forsøk, løsning åpnet før svar, feil på prøveeksamen), med den viktigste eksamenstypen øverst. Samme oppgave igjen eller nye tall |
| Prøveeksamen 2026 | Fem oppgaver satt sammen etter prognosen, med tidtaking og automatisk retting. Kan også skrives ut med fasit bakerst og rettes på skjerm etterpå |
| Tidligere eksamener | 10 sett, 40 oppgaver, 143 deloppgaver med ordrett tekst, fasit og løsningsmetode. Hver deloppgave viser hvilke kapitler den bygger på, med lenke til teorien |
| Teori | Kapittel 1–13: begreper, formler, fremgangsmåter, eksempler, typiske feil, Excel-funksjoner |
| Quiz | 258 flervalgsspørsmål. Spørsmål du svarer feil på, kommer igjen i senere runder (høyst fem per runde) til du svarer riktig, og kan også repeteres for seg |
| Kjenn igjen oppgaven | En egen quiz under Quiz, med ordrett eksamenstekst uten tittel, kapittel eller hint. 36 hele oppgaver: hvilken av 7 oppgavetyper er det? 122 delspørsmål: hva ber formuleringen deg om å gjøre (48 fremgangsmåter, med vanlige feilgrep blant svarene)? Etter svaret markeres ordene som avslører det, og forklaringen sier hvordan typen kjennes igjen, hvordan du starter og hvilken mal i eksamensboka som passer, med lenke rett til oppgaven i eksamenssettet. Feil svar kommer igjen i senere runder. Kjennetegnene står også samlet til å slå opp i. «Feller i teksten» er en egen del: 13 hele oppgavetekster der du merker opplysningene som ikke skal med i kontantstrømmen (20 feller blant 66 merkbare opplysninger: sunk cost, fordelte felleskostnader, avskrivninger, det bedriften har uansett og verdier den ikke får betalt for). Etterpå er fasiten markert i teksten, og hver felle er forklart med tallene fra løsningsforslaget |
| Formler og kalkulatorer | Søkbar formelsamling, og kalkulatorer for NNV/IR, lån, obligasjon og WACC/saldo |
| Excel (`excel/`) | `OKAD221_oppgaver.xlsx`: alle 40 eksamensoppgaver 2016–2025 med ordrett tekst, én fane per kapittel og nyeste eksamen først. Et oransje merke til venstre for et delspørsmål («+ kap 3») viser pensum fra andre kapitler, og kapitteloppgavene fra boka med oppgavetype og tall. `OKAD221_fasit.xlsx`: svar og løsning i samme rekkefølge, og merknader til løsningsforslagene. Lastes ned fra Tidligere eksamener, fra hver oppgave i eksamenssettene (med navnet på fanen) og fra «Øv på kapitlet» i teorien. `OKAD221_eksamen.xlsx` («eksamensboka») er én fil til selve eksamen: fanen «Start» viser hvilken mal som passer til hver oppgavetype, sju malfaner regner ut svaret med synlige formler når tallene fra oppgaven skrives i de blå cellene (tomme deler gir tomme svar, og rød tekst sier fra når oppgaven går utover det arket regner), og formelark og fasiten per kapittel ligger i samme fil med lenker begge veier. Lastes ned fra Tidligere eksamener, og hver eksamensoppgave viser hvilken mal som passer |

Fremdrift lagres i nettleserens `localStorage`. Den kan flyttes til en annen enhet fra forsiden (Innstillinger): last ned en fil eller kopier som tekst, og hent den inn på den andre enheten. Ved henting kan man slå sammen (beholder det beste fra begge, idempotent) eller erstatte. Repetisjonslisten for oppgaver, quizspørsmålene som venter på repetisjon, og svarene i «Kjenn igjen oppgaven» (også «Feller i teksten») følger med.

## Kilder og forbehold

Bygget på eksamenssettene med løsningsforslag (2016–2025), forelesningslysbildene og
løsningsforslagene til kapitteloppgavene i Bredesen, *Investering og finansiering* (7. utg.).

- Regnemotoren (`js/fin.js`) er kontrollert mot fasit i løsningsforslagene.
- Lysbildenes formler og tabeller var bilder og er rekonstruert fra standardteori; teoristoffet bør leses sammen med læreboka.
- Løsningsforslaget til 2025 oppgave 5b bygger på andre tall enn eksamensteksten. Siden viser begge.
- Eksamen varer 4 timer (oppgitt av emneansvarlig student). Tillatte hjelpemidler sto ikke i eksamensfilene. Om egne Excel-filer er tillatt, må sjekkes i eksamensinformasjonen før eksamensboka tas med.
- Malene i eksamensboka er kontrollert mot fasit med 32 eksempler fra eksamens- og kapitteloppgavene, men bare i LibreOffice. De dekker ikke opsjoner, leasing, factoring og kredittvurdering. De regner høyst 10 år, og serielån og frie betalingsrekker høyst 60 terminer. Utover det viser malen en advarsel i rød tekst.
- Prognosen for 2026 er et anslag ut fra mønstre, ikke en fasit.

## Utforming

Siden er et arbeidsverktøy, ikke en presentasjon. Reglene den følger:

- Ingen kort, skygger eller gradienter. Struktur lages med linjer og typografi.
- Størrelse følger viktighet: forsiden er en arbeidsliste der oppgavetypene er rangert etter eksamensvekt.
- Grønt betyr «kan trykkes». Gul markeringstusj betyr «dette er svaret». I «Feller i teksten» har opplysningene som kan merkes, prikket grønn strek, det du merker, strykes ut, og fasiten får gul tusj.
- Tabeller er satt som en hovedbok: tall i fastbredde, dobbeltstrek under sumrader.
- Hver handling har et svar når noe går galt: tomt eller ugyldig svar, gjenkjente feiltyper (fortegn, desimal i stedet for prosent, størrelsesorden), søk uten treff, ukjente lenker (også til en oppgave som ikke finnes i et eksamenssett), sperret lagring, ufullstendig prøveeksamen, ugyldige kalkulatorfelt og fremdriftsfiler som er tomme, ødelagte, fra en nyere versjon eller fra et annet program.
- Mobil har egen meny nederst og større trykkflater, ikke bare stablet desktop. Under prøveeksamenen er klokkeraden én rad, og det du hopper til, havner under den. Årstabeller med få poster vises med årene som rader. En tabell som fortsatt er bredere enn skjermen, har fast første kolonne, en strek i høyre kant og teksten «Rull sidelengs» under. Formler, Quiz og Kalkulatorer ligger under Teori og vises som en rad øverst på disse fire sidene. På PC står Kalkulatorer i toppmenyen.
- En lenke til siden du står på, viser siden på nytt fra toppen i stedet for å gjøre ingenting.
- En lenke til en bestemt oppgave i et eksamenssett (`#/eksamen/2023/4c`) viser oppgaven øverst på skjermen, med en strek i margen og fokus. Fasiten åpnes ikke.
- Tall brytes aldri over to linjer: tusenskillet og mellomrommet før «%», «kr», «dager», «år», «tusen», «prosentpoeng», «prosent», «mill.», «millioner», «mnd.», «måneder» og «timer» er hardt mellomrom i alt som vises.

## Utvikling

```bash
node tools/check.js 300
```

Røyk-tester alle generatorer over 300 frø og skriver ut antall eksamener, teorikapitler og quizspørsmål (og kontrollerer at hvert quizspørsmål får en unik id, har fire ulike svaralternativer, et gyldig riktig svar og en forklaring). At forklaringen nevner hvert feil tallalternativ, kontrolleres i `e2e.js`. Skriptet kontrollerer også merkingen i `js/data/kjenn.js`: at hver oppgave og hvert delspørsmål finnes, at typen eller grepet finnes, at signalordene treffer teksten (minst to for en hel oppgave, minst ett for et delspørsmål), og at hvert grep har minst tre gyldige feilsvar. For «Feller i teksten» kontrolleres at hver opplysning er et ordrett utdrag som finnes nøyaktig én gang i ett avsnitt eller én tabellcelle, at utdragene ikke overlapper, at typen finnes og har forklaring, og at hver tekst har minst én felle og minst to opplysninger som skal med.

```bash
node tools/verify.js 1000
```

Faglig kontroll uten generatorenes egen fasit: regnefunksjonene for de 18 nyeste oppgavetypene mot tall i `kilder/` (eksamen 2022 og 2023, kapittel-LF 2.1, 4.11, 4.13, 6.1, 6.5, 6.9, 7.7b, 7.8, 8.1, 8.3, 8.8, 8.9, 8.10, 8.12, 11.13, 12.1, 12.2, 12.3 og 12.5, og forelesningens factoringeksempel 7-10), og uavhengig etterregning fra oppgaveteksten for de samme generatorene.

```bash
python3 -m http.server 8765
```

```bash
node tools/e2e.js /tmp/skjermbilder
```

Nettlesertest (Playwright): alle sider i fire skjermstørrelser, svarsjekk og feiltilstander, prøveeksamen fra start til retting, prøveeksamen på papir (utskrift, fasit på ny side), flytting av fremdrift (eksport, import, sammenslåing, ugyldige filer), repetisjonslisten (fylles, tømmes, prøveeksamen, flytting), quizrepetisjon (fylles, tømmes, høyst fem per runde, flytting, ugyldige data), oppgavetypene fra bølge 7 (fasit, toleranse for målsøking, stjernediagram på mobil, i mørkt tema og på utskrift), bølge 8 (fasit, svar i tusen kroner, fortegn, kapittel 12 i teori og Øv, utenfor prøveeksamenen) og bølge 9 (factoring og nøkkeltall: fasit, svar i dager, typiske forvekslinger, tabeller i 320 px, og at alle oppgaver med dager oppgir antall dager i året), bølge 10 (quizspørsmålene om factoring og nøkkeltall: alle kommer i repetisjonsrunden, gir forklaring ved feil svar og får plass i 320 px), bølge 11 (kontantrabatt, kredittpolitikk, Altmans Z og kapittel 9: det samme, og at hvert feil tallalternativ er forklart og tall ikke brytes over to linjer), bølge 12 (kapittel 1 i quizen: det samme, og hardt mellomrom i tusenskillet på alle sider: teori, eksamener, formler, kalkulatorer og alle generatorer med løsninger), bølge 13 (hardt mellomrom mellom tall og «%» eller «kr» på alle sider, også på tvers av tekstnoder, og at «kroner» og «kreditt» er urørt), bølge 14 (det samme for «dager», «år», «tusen» og «prosentpoeng», og at «årlig» og «i år 1» er urørt), bølge 15 (det samme for «prosent», «mill.», «millioner», «mnd.», «måneder» og «timer», og at «prosentvis» og «millionær» er urørt), bølge 16 (kapittel 2, 3, 5 og 6 i quizen: minst 16 spørsmål, hvert feil tallalternativ forklart, riktig svar på alle fire plassene, full runde, repetisjon og 320 px), bølge 17 (hvert feil tallalternativ forklart i alle 13 kapitler, riktig svar på alle fire plassene i hvert kapittel, og de nye spørsmålene i kapittel 10 og 13), bølge 18 (de nye spørsmålene i kapittel 8 og 11), bølge 19 (prøveeksamenen i 320 og 390 px: klokkeraden på én rad, hopp og fokus under raden, også når tiden er ute, beskjed om hvilke oppgaver som mangler svar, resultattabellen uten sidelengs rulling, og Excel-formler som brytes etter semikolon i alle 43 oppgavetyper), bølge 20 (brede tabeller i 320 og 390 px: snudde årstabeller med de samme tallene, fast første kolonne, strek i kanten og hint når tabellen kan rulles, tastatur og skjermleser, utskrift og PC som før), bølge 21 (de nye spørsmålene i kapittel 1 og 9), bølge 22 (modifisert internrente og lisens eller egenproduksjon: fasit i 320 og 390 px, MIR mellom kravet og IR, fortegn, begge utfall, plassering i teori, Øv og temaer, utenfor prøveeksamenen, og de nye spørsmålene i kapittel 4, 6 og 8), bølge 23 (de nye spørsmålene i kapittel 10 og 11: riktig svar på alle fire plassene, hvert tall i feil alternativer forklart, kapittelrunde og repetisjon, 320 px), bølge 24 (det samme for de nye spørsmålene i kapittel 3 og 7), bølge 27 (Kalkulatorer i toppmenyen og i raden under Teori på mobil, Øv-lenkene i prognosen som lukket nedtrekksmeny med tastatur og i 320 px, pensum med riktige kapitler på alle 143 deloppgaver, kapittelmerket i Excel), bølge 26 (nedlasting av Excel-filene: lenker med filstørrelse på Tidligere eksamener, fane per oppgave og per kapittel i teorien, ingen lenke for kapittel 1, filene finnes og er xlsx, nedlasting med riktig filnavn, siden virker uten datafilen, nyeste eksamen først, 320 px og PC), bølge 28 (eksamensboka: nedlasting med filstørrelse på Tidligere eksamener, mal per eksamensoppgave, siden virker med en datafil uten boka, fanene og lenkene i boka, lagrede verdier uten feilverdier, ingen bilder, makroer eller lenker til andre filer, og at malene gir fasitsvarene), bølge 29 («Kjenn igjen oppgaven»: alle 158 spørsmål ett for ett i 320 px med fire ulike svar, ingen tittel eller hint i teksten, markerte signalord og forklaring med mal og lenke til eksamenssettet, forklaring på hvorfor et feil svar er feil, repetisjon, rundenes sammensetning, flytting av fremdrift, ødelagt lagring, tastatur, kontrast i mørkt tema, og at siden virker uten datafilen), bølge 30 (lenker rett til oppgaven eller deloppgaven i eksamenssettet i 320, 390 og 1200 px: øverst på skjermen under topplinjen, fokus og strek i margen, lukket fasit, ukjent oppgave, alle 158 lenker fra «Kjenn igjen oppgaven», ny fane uten at runden går tapt; de to feilsvarene som kunne forsvares; oppgaveteksten åpen der delspørsmålet ikke kan avgjøres uten den; eksamensboka uten feilverdier i tomme faner og med advarsler utenfor grensene), bølge 31 («Feller i teksten»: alle 13 tekster én for én i 320 px med hver opplysning ordrett og merkbar, minst 24 px å trykke på, tomt svar, riktig svar med fasit og forklaring, feil svar med oversette feller og det som skal med, repetisjon, rundenes sammensetning, ekte trykk, flytting av fremdrift, fremdrift lagret før bølgen, tastatur, kontrast i mørkt tema, og at siden virker uten merkingen), tastaturnavigasjon, kontrast (WCAG AA) i lyst og mørkt tema, trykkflater på mobil og sperret lagring.

Når JS eller CSS endres, økes versjonsnummeret (`?v=`) på alle filene i `index.html`. GitHub Pages lar nettleseren mellomlagre filene i 10 minutter, og uten nytt nummer kan en ny `index.html` blandes med gamle skript. Gi ikke filer navn som ligner sporing eller reklame (analyse, analytics, track, stats, ads): reklame- og sporingsblokkere stopper dem, og da mangler deler av siden.

```bash
python3 tools/excel.py
```

Lager Excel-arbeidsbøkene i `excel/` på nytt fra de samme dataene som siden bruker (`js/data/eksamen-*.js` og `kilder/kapittel_lf.md`). Skriptet lager også `js/data/excel.js` med filstørrelsene og hva hver kapittelfane inneholder, som siden bruker i lenkene. Kjør det etter endringer i eksamensdataene, og øk versjonsnummeret.

Eksamensboka lages av det samme skriptet. Malfanene ligger i `tools/excel_mal.py`, og «Start» og «Formler» hentes fra prognosen og teorien på siden. Finnes LibreOffice (`soffice`) på maskinen, regnes formlene ut og resultatene lagres i filen, så tallene vises også i forhåndsvisning og beskyttet visning. Uten LibreOffice lages boka uten lagrede verdier, og Excel regner dem ut når den åpnes.

```bash
python3 tools/excel_check.py
```

Kontrollerer malene: hver malfane bygges tom, fylles med tallene fra en eksamensoppgave (32 eksempler i `CASES` i `tools/excel_mal.py`), regnes ut av LibreOffice og sammenlignes med fasiten. Ingen fane skal vise en feilverdi, verken helt tom eller når bare én del er fylt ut, og advarslene skal være tomme. Inndata utenfor det arket kan regne (`VARSLER`: levetid eller løpetid over 10 år, over 60 terminer, sannsynligheter som ikke summerer til 1) skal gi en advarsel. Deretter kontrolleres filen i `excel/`: de lagrede verdiene skal være eksempelets fasit, ingen celle skal vise en feilverdi, og ingen advarsel skal vises. Krever LibreOffice. Kjør den etter hver endring i malene, og legg til et eksempel i `CASES` når en mal får en ny del. En ny grense i en mal får en advarsel med `m.warn(...)` og et tilfelle i `VARSLER`.

Struktur: `js/fin.js` (finansfunksjoner), `js/gen/*.js` (oppgavegeneratorer; `ir.js` har følsomhet på internrenten, leasing og internrente etter skatt, `salg.js` salg av driftsmiddel, `kreditt.js` kapittel 12 og factoring, `k4.js` obligasjoner, modifisert internrente og lisens eller egenproduksjon), `js/data/*.js`
(eksamener, teori, quiz, prognose i `prognose.js`, og `kjenn.js` med merkingen til «Kjenn igjen oppgaven»), `js/app.js` (visninger).

«Kjenn igjen oppgaven» lager spørsmålene av eksamenstekstene i `eksamen-*.js`. `js/data/kjenn.js` sier bare hvilken oppgavetype hver oppgave er, hvilket grep hvert delspørsmål ber om, og hvordan typen eller grepet kjennes igjen (kjennetegn, fremgangsmåte, mal, signalord og feilsvar). `vis: true` på et grep holder oppgaveteksten åpen når delspørsmålet ikke kan avgjøres uten den. «Feller i teksten» ligger i samme fil: `fellerTyper` (hvorfor en opplysning skal eller ikke skal med, og hva den kjennes på) og `feller` (for hver oppgave: ordrette utdrag med type og forklaring). En ny tekst kommer med når den legges inn der, med fasit fra løsningsforslaget. Et nytt eksamenssett kommer med i quizen når oppgavene og delspørsmålene er lagt inn i `oppgaver` og `deler` i den filen.
