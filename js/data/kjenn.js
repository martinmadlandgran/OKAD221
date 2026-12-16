/* «Kjenn igjen oppgaven»: hvilken oppgavetype en eksamenstekst er, og hva et delspørsmål ber deg om å gjøre.
 *
 * Spørsmålene lages av de ordrette eksamenstekstene i eksamen-*.js. Denne filen sier bare hvilken type hver oppgave er
 * (oppgaver), hvilket grep hvert delspørsmål ber om (deler), og hvordan typen eller grepet kjennes igjen.
 *
 *   typer[nøkkel]  navn   svaralternativet
 *                  naar   kjennetegnet, skrevet så det passer etter «Det passer når …»
 *                  start  de første stegene
 *                  mal    fanen i eksamensboka (excel/OKAD221_eksamen.xlsx)
 *                  ov     oppgavetypen under Øv
 *                  sig    ord i teksten som avslører typen (regulære uttrykk, uten skille mellom store og små bokstaver).
 *                         Et treff må begynne ved starten av et ord. Skal slutten av et sammensatt ord med, begynner uttrykket med \\p{L}*.
 *                  lik    typene den oftest forveksles med (alltid med som svaralternativ)
 *   grep[nøkkel]   g      oppgavetypen grepet hører til
 *                  gjor   svaralternativet: hva du gjør
 *                  naar, mal, sig som over. slik: fremgangsmåten. ctx: ord som markeres i oppgaveteksten over delspørsmålet
 *                  vis    true når delspørsmålet ikke kan avgjøres uten oppgaveteksten. Da står teksten åpen også når den er lang
 *                         (ellers er en oppgavetekst over 700 tegn lukket til du åpner den eller har svart)
 *                  lik    grep som er feil for de samme delspørsmålene (svaralternativer). Minst tre.
 *                  aldri  bare for vanlige feilgrep (nøkkel som begynner med x-): hvorfor grepet er feil. De har ingen delspørsmål.
 */
(function (root) {
  'use strict';
  const O = (root.OKAD = root.OKAD || {});
  const KRAV = 'avkastningskrav\\p{L}* (er|på|settes til) \\d[\\d,]*\\s?%';

  const typer = {
    ett: {
      navn: 'Ett prosjekt før skatt: kontantstrøm, nåverdi og internrente',
      naar: 'teksten beskriver ett prosjekt med pris, mengde, kostnader og investering, avkastningskravet er oppgitt direkte, og skatt er ikke nevnt eller skal ses bort fra',
      start: 'Sett opp kontantstrømmen år for år: dekningsbidrag minus betalbare faste kostnader, investeringen i år 0, salgsverdien i siste år og endringen i arbeidskapital. Regn nåverdi med kravet, og internrente.',
      mal: '«Mal Prosjekt», del A og B', ov: 'k2-prosjekt-for-skatt',
      sig: [KRAV, 'se bort fra skatt\\p{L}*', 'arbeidskapital\\p{L}*', 'anleggsmid\\p{L}+|oppgradering\\p{L}*|produksjonsanlegg\\p{L}*'],
      lik: ['skatt', 'to'],
    },
    to: {
      navn: 'To alternativer der bare ett kan velges: sammenlign nåverdiene',
      naar: 'teksten beskriver to alternativer (prosjekt A og B, to maskiner, to produkter) der bare ett kan velges, ofte med ordene «gjensidig utelukkende», og avkastningskravet er oppgitt direkte',
      start: 'Sett opp kontantstrømmen for hvert alternativ, og regn nåverdi og internrente for begge. Velg etter nåverdi. Internrenten av differansen mellom kontantstrømmene er kravet som gir lik nåverdi.',
      mal: '«Mal Prosjekt», del C', ov: 'k4-to-prosjekter-fisher',
      sig: ['gjensidig utelukkende', 'to (prosjekter|leverandører)', 'enten[^.]{0,60} eller', 'maskin A og maskin B|prosjekt A (og|eller) B|prosjekt [XY]', 'valget mellom', 'hvilket alternativ|hvilket av disse to', KRAV, 'se bort fra skatt\\p{L}*'],
      lik: ['ett', 'levetid'],
    },
    skatt: {
      navn: 'WACC og nåverdi etter skatt',
      naar: 'teksten har skattesats og saldoavskrivning, og avkastningskravet er ikke oppgitt: du får risikofri rente, markedsavkastning, beta, lånerente og andel gjeld eller egenkapital i stedet',
      start: 'Regn egenkapitalkravet med kapitalverdimodellen, og deretter WACC. Sett opp kontantstrømmen etter skatt uten avskrivninger, med arbeidskapital, og legg til nåverdien av skattebesparelsen på saldoavskrivningene.',
      mal: '«Mal WACC og skatt»', ov: 'k8-nv-etter-skatt-komplett',
      sig: ['skattesats\\p{L}*', 'saldo\\p{L}*', 'aksjebeta|egenkapitalbeta', 'risikofri rente', 'markedsavkastning\\p{L}*|markedsportefølje\\p{L}*', 'gjeldsandel\\p{L}*|egenkapitalandel\\p{L}*|\\d+\\s?% (egenkapital|gjeld)|gjeld og egenkapital', 'skattemessig gunstigste'],
      lik: ['ett', 'to'],
    },
    obl: {
      navn: 'Obligasjoner: kurs, avkastning til forfall og durasjon',
      naar: 'teksten handler om obligasjoner med pålydende, kupongrente og løpetid, og oppgir markedsrente eller spotrenter',
      start: 'Sett opp kupongene og pålydende år for år. Kursen er nåverdien av dem. Avkastning til forfall er internrenten når du betaler kursen i dag, og durasjonen er tidsveid nåverdi delt på kursen.',
      mal: '«Mal Obligasjon»', ov: 'k4-obligasjon-kurs-ytm-durasjon',
      sig: ['obligasjon\\p{L}*', 'pålydende', 'kupongrente\\p{L}*', 'spotrente\\p{L}*', 'løpetid\\p{L}*|løper ut|utløper'],
      lik: ['laan', 'port'],
    },
    laan: {
      navn: 'Lån: terminbeløp, restgjeld og effektiv rente',
      naar: 'teksten handler om et lån med nominell rente, løpetid, etableringsgebyr og termingebyr, oftest et annuitetslån med månedlige betalinger',
      start: 'Regn renten per termin (nominell rente delt på antall terminer i året) og terminbeløpet med AVDRAG. Effektiv rente er internrenten av kontantstrømmen med alle gebyrer, regnet om til år.',
      mal: '«Mal Lån», del A', ov: 'k7-annuitetslan-maanedlig',
      sig: ['annuitetslån\\p{L}*', 'nominell\\p{L}* (års)?rente', 'etableringsgebyr\\p{L}*|gebyrer', 'termingebyr\\p{L}*', 'lån\\p{L}*', 'månedlig\\p{L}*'],
      lik: ['obl', 'ett'],
    },
    port: {
      navn: 'Aksjer og portefølje: forventning, standardavvik og samvariasjon',
      naar: 'teksten har to eller tre aksjer med sannsynligheter for ulike utfall, oppgitt som avkastning eller som kurser',
      start: 'Regn forventet avkastning og standardavvik for hver aksje. Er det oppgitt kurser, regner du først om til avkastning. Deretter kommer kovarians, korrelasjon og porteføljen.',
      mal: '«Mal Portefølje»', ov: 'k10-to-aksjer-tilstander',
      sig: ['aksje\\p{L}*', 'sannsynlighet\\p{L}*|sann\\. ?het', 'startkurs\\p{L}*|sluttkurs\\p{L}*|kursen', 'avkastning\\p{L}*', 'utfall'],
      lik: ['obl', 'skatt'],
    },
    levetid: {
      navn: 'Økonomisk levetid: hvor lenge eiendelen bør beholdes',
      naar: 'teksten har én maskin eller ett anlegg, og en tabell som viser kontantstrøm og salgsverdi for hvert år den kan beholdes',
      start: 'Regn nåverdien for hver mulig levetid, med salgsverdien som innbetaling i det siste året. Engangsinvestering: velg høyest nåverdi. Utskifting i all fremtid: velg høyest nåverdiannuitet.',
      mal: '«Mal Levetid»', ov: 'k4-okonomisk-levetid',
      sig: ['salgsverdi\\p{L}*|utrangeringsverdi\\p{L}*', 'netto kontantstrøm|innbetaling\\p{L}*', 'utbetaling\\p{L}*', 'for ulike år|hvor mange år', KRAV],
      lik: ['to', 'ett'],
    },
    // Bare som gruppe for delspørsmål. Ingen hel oppgave 2016–2025 har felles innledning om ren renteregning.
    rente: { navn: 'Renteregning: nåverdi, sluttverdi og annuitet', mal: '«Mal Rente»' },
  };

  const oppgaver = {
    '2025-1': 'ett', '2023-1': 'ett', '2022-1': 'ett', '2018-1': 'ett', '2017-2': 'ett',
    '2024-1': 'to', '2021-1': 'to', '2020-1': 'to', '2019-1': 'to', '2017-4': 'to', '2016-1': 'to',
    '2025-5': 'skatt', '2024-4': 'skatt', '2023-4': 'skatt', '2022-4': 'skatt', '2021-4': 'skatt', '2020-4': 'skatt', '2019-3': 'skatt', '2018-4': 'skatt', '2016-3': 'skatt',
    '2025-2': 'obl', '2024-2': 'obl',
    '2023-2': 'laan', '2022-2': 'laan', '2021-2': 'laan', '2018-2': 'laan',
    '2025-4': 'port', '2024-3': 'port', '2023-3': 'port', '2022-3': 'port', '2021-3': 'port', '2020-3': 'port', '2016-4': 'port',
    '2020-2': 'levetid', '2018-3': 'levetid', '2017-3': 'levetid',
  };

  const grep = {
    // ---------- Prosjekt før skatt ----------
    'nv-ir': { g: 'ett',
      gjor: 'Sett opp kontantstrømmen år for år, og regn nåverdi med kravet og internrente',
      naar: 'oppgaven ber om nåverdi og internrente for ett prosjekt og spør om det er lønnsomt',
      slik: 'Kontantstrømmen er dekningsbidrag minus betalbare faste kostnader, investeringen i år 0, salgsverdien i siste år og endringen i arbeidskapital. Nåverdi = år 0 + NNV(krav; år 1 til n). Internrente = IR(år 0 til n). Prosjektet er lønnsomt når nåverdien er positiv, og da er internrenten høyere enn kravet.',
      mal: '«Mal Prosjekt», del A', sig: ['nåverdi', 'internrente', 'lønnsomt'],
      lik: ['nv-skatt', 'payback', 'x-res-nv', 'kritisk-faste'] },
    'nv-ir-to': { g: 'to',
      gjor: 'Regn nåverdien for hvert alternativ med kravet, og velg det med høyest nåverdi',
      naar: 'oppgaven spør hvilket av to alternativer som bør velges',
      slik: 'Sett opp kontantstrømmen for hvert alternativ, og regn nåverdi (og internrente når oppgaven spør om det). Når bare ett kan velges, avgjør nåverdien. Høyest internrente er ikke nok når alternativene har ulik størrelse eller tidsprofil.',
      mal: '«Mal Prosjekt», del C', sig: ['maskin A eller maskin B', 'begge prosjektene', 'hvert av prosjektene', 'hvilket prosjekt', 'velge', 'anbefale', 'mest lønnsomt'],
      lik: ['x-ir-hoyest', 'x-payback-kortest', 'nv-skatt', 'kritisk-salg', 'lik-annuitet'] },
    fisher: { g: 'to',
      gjor: 'Finn internrenten av differansen mellom de to kontantstrømmene',
      naar: 'oppgaven spør hvilket avkastningskrav som gir to prosjekter samme nåverdi, eller om et annet krav kan snu valget',
      slik: 'Trekk den ene kontantstrømmen fra den andre, år for år, og bruk IR på differansen. Det er kravet der nåverdiene er like (Fisher-renten). Er kravet lavere enn dette, vinner det ene prosjektet. Er det høyere, vinner det andre.',
      mal: '«Mal Prosjekt», del C', sig: ['hvilket avkastningskrav', 'identisk nåverdi', 'samme nåverdi', 'et annet avkastningskrav', 'differanseinvestering\\p{L}*', 'endre rangeringen', 'gjøre om på din anbefaling'],
      lik: ['nv-ir', 'kritisk-salg', 'wacc', 'lik-annuitet', 'obl-ytm'] },
    rangering: { g: 'to',
      gjor: 'Velg etter nåverdi, og vis med internrenten av differansen at metodene da er enige',
      naar: 'nåverdi og internrente peker på hvert sitt prosjekt, og oppgaven ber om en begrunnet anbefaling',
      slik: 'Når bare ett prosjekt kan velges, gjelder høyest nåverdi. Internrenten kan rangere feil når prosjektene har ulik størrelse, levetid eller tidsprofil. Regn internrenten av differansen mellom kontantstrømmene. Er den høyere enn kravet, lønner merinvesteringen seg, og da gir begge metodene samme svar.',
      mal: '«Mal Prosjekt», del C', sig: ['hvilket prosjekt vil du anbefale', 'begrunn\\p{L}*', 'forskjellig rangering', 'må gi identisk svar', 'innstill'],
      lik: ['x-ir-hoyest', 'x-payback-kortest', 'folsomhet', 'kritisk-salg'] },
    'kritisk-salg': { g: 'ett',
      gjor: 'Flytt nåverdibeløpet til salgsåret med (1 + krav) opphøyd i antall år, og juster salgsverdien med det',
      naar: 'oppgaven spør hvor lav eller høy salgsverdien ved levetidens slutt må være',
      slik: 'Salgsverdien kommer bare i siste år. Et beløp i nåverdi tilsvarer nåverdi · (1 + krav)^år i salgsåret. Laveste salgsverdi = salgsverdien − nåverdien · (1 + krav)^år. Skal nåverdien øke med et bestemt beløp, legger du beløpet · (1 + krav)^år til salgsverdien.',
      mal: '«Mal Prosjekt», del B', sig: ['minst selges for', 'salgsverdien[^.?]{0,40}minst', 'utrangeringsverdien', 'ved levetidens slutt', 'for at prosjektet skal være lønnsomt', 'for at nåverdien skal være den samme'],
      lik: ['kritisk-faste', 'lik-annuitet', 'salg-saldo', 'maks-pris', 'fisher'] },
    'kritisk-faste': { g: 'ett',
      gjor: 'Gjør prosjektets nåverdi om til et årlig beløp (annuitet). Så mye kan den årlige kostnaden øke',
      naar: 'oppgaven spør hvor mye en kostnad som er lik hvert år, kan øke før prosjektet blir ulønnsomt',
      slik: 'Nåverdiannuitet = −AVDRAG(krav; levetid; nåverdi). En kostnad som kommer hvert år, kan øke med akkurat dette beløpet før nåverdien er 0. Høyeste faste kostnad = dagens faste kostnad + nåverdiannuiteten.',
      mal: '«Mal Prosjekt», del B', sig: ['hvor høye kan de faste kostnadene', 'for at prosjektet skal være lønnsomt'],
      lik: ['kritisk-salg', 'maks-pris', 'payback', 'nv-ekstra-aar', 'kritisk-mengde'] },
    'kritisk-mengde': { g: 'ett',
      gjor: 'Gjør prosjektets nåverdi om til et årlig beløp (annuitet), og del på dekningsbidraget per enhet',
      naar: 'oppgaven spør hvor få enheter som må selges per år, og mengden er lik hvert år',
      slik: 'Nåverdiannuiteten viser hvor mye den årlige kontantstrømmen kan falle. Hver enhet gir pris minus variabel enhetskostnad. Mengden kan falle med nåverdiannuitet delt på dekningsbidrag per enhet. Varierer mengden fra år til år, bruker du Målsøking i stedet.',
      mal: '«Mal Prosjekt», del A og B', sig: ['laveste antall', 'pr\\. år', 'for at prosjektet skal være lønnsomt'],
      lik: ['kritisk-faste', 'kritisk-salg', 'payback', 'maks-pris'] },
    folsomhet: { g: 'ett',
      gjor: 'Finn hvor mye pris og mengde hver for seg kan falle før nåverdien er 0',
      naar: 'oppgaven ber om en følsomhetsanalyse, eller vil kartlegge usikkerheten i enkelte faktorer',
      slik: 'Endre én faktor om gangen. Gjør nåverdien om til en nåverdiannuitet. Prisen kan falle med annuiteten delt på årlig mengde, og mengden med annuiteten delt på dekningsbidraget per enhet. Faktoren med minst margin er den prosjektet er mest følsomt for.',
      mal: '«Mal Prosjekt», del A og B', sig: ['følsomhetsanalyse', 'usikkerheten', 'pris og salgsmengde'],
      lik: ['payback', 'x-ir-hoyest', 'fisher', 'div-gevinst', 'nv-ir'] },
    'lik-annuitet': { g: 'ett',
      gjor: 'Finn nåverdien av beløpene som skal byttes ut, og gjør den om til like årlige beløp (annuitet)',
      naar: 'ujevne beløp eller ett enkelt beløp skal byttes ut med like årlige beløp, og nåverdien skal være uendret',
      slik: 'Regn nåverdien av det som byttes ut: beløp / (1 + krav)^år for ett beløp, NNV for flere. Gjør nåverdien om til en annuitet med −AVDRAG(krav; antall år; nåverdi). Da er prosjektets nåverdi den samme som før.',
      mal: '«Mal Rente», del B og D', sig: ['like store', 'annuitet\\p{L}*', 'årlig\\p{L}* beløp\\p{L}*', 'årlig kompensasjon', 'samme nåverdi', 'nåverdien skal (bli|være) den samme', 'i stedet for'],
      lik: ['kritisk-salg', 'nv-ekstra-aar', 'payback', 'maks-pris', 'fisher'] },
    'maks-pris': { g: 'ett',
      gjor: 'Regn nåverdien av de årlige besparelsene. Så mye mer kan investeringen koste',
      naar: 'oppgaven spør hvor mye mer en investering kan koste når den gir lavere kostnader eller høyere inntekter hvert år',
      slik: 'Besparelsen hvert år er endringen per enhet ganger mengden. Nåverdien av besparelsene er det høyeste tillegget i pris. I malen: endre kostnaden og se hvor mye nåverdien øker.',
      mal: '«Mal Prosjekt», del A', sig: ['hvor mye kan man betale', 'redusere de variable enhetskostnadene', 'mer avansert maskin'],
      lik: ['kritisk-salg', 'payback', 'kritisk-faste', 'arskostnad', 'fisher'] },
    'nv-ekstra-aar': { g: 'ett',
      gjor: 'Regn nåverdien av kontantstrømmene i de ekstra årene, diskontert helt tilbake til i dag',
      naar: 'oppgaven spør hva noe som skjer senere, er verdt i dag («regnet i dagens verdi»)',
      slik: 'Finn kontantstrømmen i hvert av de ekstra årene. Diskonter hvert beløp med (1 + krav)^år, der året telles fra i dag. To ekstra år etter en avtale på fem år er år 6 og 7, ikke år 1 og 2.',
      mal: '«Mal Rente», del D', sig: ['forlenge\\p{L}*', 'i 2 år etter', 'dagens verdi'],
      lik: ['lik-annuitet', 'payback', 'kritisk-salg', 'fv-skift', 'maks-pris'] },
    payback: { g: 'ett',
      gjor: 'Summer kontantstrømmen år for år til investeringen er tjent inn',
      naar: 'oppgaven spør om tilbakebetalingstid (pay-back)',
      slik: 'Akkumuler kontantstrømmen fra år 0. Tilbakebetalingstiden er året der summen går fra minus til pluss, med en brøkdel av året når kontantstrømmen kommer jevnt. Metoden ser bort fra rente og fra alt som skjer etter at investeringen er tjent inn.',
      mal: '«Mal Prosjekt», del A', sig: ['pay-?back', 'tilbakebetalingstid\\p{L}*'],
      lik: ['nv-ir', 'perioder', 'obl-durasjon', 'levetid-en', 'restgjeld'] },

    // ---------- Obligasjoner ----------
    'obl-kurs': { g: 'obl',
      gjor: 'Regn nåverdien av kupongene og pålydende med markedsrenten',
      naar: 'oppgaven ber om kursen på en obligasjon, og markedsrenten (avkastningskravet) er oppgitt',
      slik: 'Kontantstrømmen er kupongen hvert år (kupongrente · pålydende) og pålydende i siste år. Kurs = nåverdien med markedsrenten. Faller renten, stiger kursen, og omvendt.',
      mal: '«Mal Obligasjon», del B', sig: ['kurs\\p{L}*', 'markedsrente\\p{L}*', 'avkastningskravet faller'],
      lik: ['obl-ytm', 'obl-durasjon', 'x-kupong-kurs', 'kurs-laan', 'terminrente'] },
    'obl-kurs-spot': { g: 'obl',
      gjor: 'Diskonter hver kupong og pålydende med spotrenten for sitt år',
      naar: 'oppgaven ber om kurs og oppgir spotrenter for hvert år i stedet for én markedsrente',
      slik: 'Kupongen i år 1 diskonteres med 1-årig spotrente, kupongen i år 2 med 2-årig spotrente opphøyd i 2, og så videre. Kursen er summen. Avkastning til forfall finner du etterpå som internrenten.',
      mal: '«Mal Obligasjon», del A og B', sig: ['kurs\\p{L}*'], ctx: ['spotrente\\p{L}*'],
      lik: ['obl-ytm', 'obl-durasjon', 'terminrente', 'x-kupong-kurs'] },
    'obl-ytm': { g: 'obl',
      gjor: 'Finn internrenten av kontantstrømmen: kursen ut i dag, kupongene og pålydende inn',
      naar: 'oppgaven ber om avkastning til forfall (YTM), eller sier hva obligasjonen omsettes for i dag',
      slik: 'Sett kursen som negativt beløp i år 0, kupongene i årene etter og kupong pluss pålydende i siste år. Avkastning til forfall = IR av rekken. Er kursen under pålydende, er den høyere enn kupongrenten.',
      mal: '«Mal Obligasjon», del B', sig: ['avkastning til forfall', 'YTM', 'Yield To Maturity', 'omsettes i dag for'],
      lik: ['obl-kurs', 'x-kupong-kurs', 'obl-durasjon', 'terminrente', 'obl-kurs-spot'] },
    'obl-durasjon': { g: 'obl',
      gjor: 'Vei hvert år med nåverdien av kontantstrømmen det året, og del summen på kursen',
      naar: 'oppgaven ber om durasjon (varighet)',
      slik: 'Regn nåverdien av kontantstrømmen i hvert år. Gang hver nåverdi med årstallet, summer, og del på kursen. Svaret er i år, og det er kortere enn løpetiden når obligasjonen har kuponger.',
      mal: '«Mal Obligasjon», del B', sig: ['durasjon\\p{L}*', 'varighet', 'Macaulay'],
      lik: ['obl-ytm', 'obl-kurs', 'payback', 'terminrente', 'levetid-en'] },
    terminrente: { g: 'obl',
      gjor: 'Regn (1 + spotrente til år t)^t delt på (1 + spotrente til år t − 1)^(t − 1), og trekk fra 1',
      naar: 'oppgaven ber om terminrenten mellom to år og oppgir spotrenter',
      slik: 'Terminrenten fra år 1 til 2 = (1 + 2-årig spotrente)² / (1 + 1-årig spotrente) − 1. Fra år 2 til 3 = (1 + 3-årig spotrente)³ / (1 + 2-årig spotrente)² − 1. Den er renten markedet venter for det ene året.',
      mal: '«Mal Obligasjon», del A', sig: ['terminrente\\p{L}*', 'mellom år \\d og \\d'], ctx: ['spotrente\\p{L}*'],
      lik: ['obl-ytm', 'obl-kurs-spot', 'x-terminrente-laan', 'realrente', 'obl-durasjon'] },

    // ---------- Lån ----------
    terminbelop: { g: 'laan',
      gjor: 'Bruk AVDRAG med månedsrenten (nominell rente / 12), antall måneder og lånebeløpet',
      naar: 'oppgaven spør hva et annuitetslån koster per måned, eller ber deg vise hvordan terminbeløpet er regnet ut',
      slik: 'Terminbeløp = −AVDRAG(nominell rente / 12; antall måneder; lånebeløp). Termingebyret kommer i tillegg. Spør oppgaven hva lånet «koster per måned», er gebyret med.',
      mal: '«Mal Lån», del A', sig: ['renter og avdrag pr\\. måned', 'koster [\\d\\s]+pr\\. mnd', 'hvordan dette beløpet er beregnet', 'månedlig ytelse', 'renter og avdrag'], ctx: ['nominell\\p{L}* (års)?rente', 'annuitetslån\\p{L}*', 'månedlig\\p{L}*'],
      lik: ['x-laan-delt', 'eff-rente', 'restgjeld', 'perioder'] },
    split: { g: 'laan',
      gjor: 'Regn én termin om gangen: rente = restgjeld · terminrente, avdrag = terminbeløp − rente',
      naar: 'oppgaven ber deg dele terminbeløpet i renter og avdrag for de første terminene',
      slik: 'Renten i en termin er restgjelden ved terminens start ganger renten per termin. Avdraget er terminbeløpet minus renten, og restgjelden faller med avdraget. Gjenta for neste termin. I Excel gir RAVDRAG renten og AMORT avdraget for en bestemt termin.',
      mal: '«Mal Lån», del A', sig: ['splitt\\p{L}*', 'de første 3 (månedene|mnd)', 'renter og avdrag det første året', 'renter, avdrag'],
      lik: ['terminbelop', 'restgjeld', 'x-laan-delt', 'eff-rente'] },
    'eff-rente': { g: 'laan',
      gjor: 'Sett opp kontantstrømmen per termin med alle gebyrer, finn internrenten og regn om til år',
      naar: 'oppgaven ber om effektiv rente på et lån eller en kreditt med gebyrer',
      slik: 'I dag mottar du lånet minus etableringsgebyret. Hver termin betaler du terminbeløp pluss termingebyr. Internrenten av rekken er effektiv rente per termin (IR, eller RENTE når beløpene er like). Effektiv årsrente = (1 + rente per termin)^terminer i året − 1.',
      mal: '«Mal Lån», del A (annuitetslån), E (serielån) eller F (fri betalingsrekke)', sig: ['effektiv\\p{L}* (års)?rente', 'etableringsgebyr\\p{L}*', 'termingebyr\\p{L}*', 'administrasjonsgebyr', 'rentefri'], ctx: ['etableringsgebyr\\p{L}*|gebyrer', 'termingebyr\\p{L}*'],
      lik: ['nominell', 'terminbelop', 'realrente', 'x-gebyr-prosent', 'restgjeld'] },
    nominell: { g: 'laan',
      gjor: 'Finn renten per termin som gir lånet som nåverdi av betalingene uten gebyr, og gang med antall terminer i året',
      naar: 'oppgaven spør hvilken nominell rente som ligger bak et oppgitt terminbeløp',
      slik: 'Trekk gebyret fra terminbeløpet. Finn renten per termin med RENTE(antall terminer; −beløp uten gebyr; lånebeløp). Nominell årsrente = rente per termin · terminer i året, uten rentes rente.',
      mal: '«Mal Lån», del F', sig: ['nominell\\p{L}* årsrente', 'til grunn', 'inklusiv gebyret'],
      lik: ['eff-rente', 'terminbelop', 'realrente', 'perioder'] },
    restgjeld: { g: 'laan',
      gjor: 'Regn nåverdien av terminbeløpene som gjenstår, med lånets rente per termin',
      naar: 'oppgaven spør om restgjelden på et tidspunkt underveis',
      slik: 'Restgjelden er nåverdien av terminbeløpene som er igjen, uten gebyr: −NÅVERDI(rente per termin; antall terminer igjen; terminbeløp). Les nøye om oppgaven sier hvor lenge du har betalt, eller hvor mye som gjenstår.',
      mal: '«Mal Lån», del A', sig: ['restgjeld\\p{L}*', 'gjenstår \\d+ år', 'etter at [^.?]{0,45}\\d år'],
      lik: ['x-restgjeld-sum', 'kurs-laan', 'perioder', 'terminbelop'] },
    perioder: { g: 'laan',
      gjor: 'Finn antall terminer som gir gjelden som nåverdi av det nye terminbeløpet (PERIODER)',
      naar: 'terminbeløpet endres, og oppgaven spør hvor lang tid det tar å betale ned gjelden',
      slik: 'Finn først gjelden på tidspunktet beløpet endres: restgjelden, eller hele lånet hvis det gjelder fra start. Antall terminer = PERIODER(rente per termin; −nytt terminbeløp uten gebyr; gjeld). Del på 12 for å få år.',
      mal: '«Mal Lån», del A', sig: ['hvor lang tid', 'endre terminbeløpet', 'øker den månedlige betalingen', 'innfri\\p{L}*', 'nedbetale'],
      lik: ['restgjeld', 'payback', 'terminbelop', 'x-gjeld-delt', 'obl-durasjon'] },
    'kurs-laan': { g: 'laan',
      gjor: 'Regn nåverdien av terminbeløpene som gjenstår, med den nye markedsrenten, og sammenlign med restgjelden',
      naar: 'et fastrentelån skal innfris etter at markedsrenten har endret seg, og oppgaven spør om overkurs eller underkurs',
      slik: 'Lånets verdi er nåverdien av de gjenstående terminbeløpene med den nye renten per termin. Restgjelden er den samme nåverdien med den gamle renten. Har renten falt, er verdien høyere enn restgjelden (overkurs, du betaler mellomlegget). Har den steget, blir det underkurs.',
      mal: '«Mal Lån», del A', sig: ['fastrente\\p{L}*', 'overkurs', 'underkurs', 'øker årsrenten', 'faller rente\\p{L}*'],
      lik: ['restgjeld', 'obl-kurs', 'eff-rente', 'perioder', 'realrente'] },
    'velg-laan': { g: 'laan',
      gjor: 'Sammenlign effektiv rente på de to lånene, og velg det laveste',
      naar: 'oppgaven ber deg velge mellom to lån',
      slik: 'Effektiv rente tar med både rente og gebyrer, og er sammenligningsgrunnlaget. Nevn også at lånene belaster likviditeten ulikt: serielånet har høyest betaling i starten.',
      mal: '«Mal Lån», del A og E', sig: ['hvilket lån', 'serielånet eller annuitetslånet'],
      lik: ['x-nominell-lavest', 'x-sum-lavest', 'kurs-laan', 'restgjeld'] },
    realrente: { g: 'laan',
      gjor: 'Regn renten etter skatt, og korriger for inflasjon: (1 + rente etter skatt) / (1 + inflasjon) − 1',
      naar: 'oppgaven oppgir skattesats og inflasjon og spør om realrenten',
      slik: 'Rente etter skatt = renten · (1 − skattesats), fordi rentene gir skattefradrag. Realrente = (1 + rente etter skatt) / (1 + inflasjon) − 1. Løsningsforslaget for 2023 går ut fra lånets effektive rente.',
      mal: '«Mal Lån», del B', sig: ['realrente\\p{L}*', 'inflasjon\\p{L}*', 'etter skatt', 'skattesats'],
      lik: ['eff-rente', 'nominell', 'x-real-minus', 'wacc'] },
    kassekreditt: { g: 'laan',
      gjor: 'Legg sammen rente på trukket beløp og provisjon av hele rammen, del på trukket beløp, og regn om til år',
      naar: 'oppgaven handler om kassekreditt med ramme (limit), provisjon og utnyttelsesgrad',
      slik: 'Regn per kvartal: rente av det som er trukket, pluss provisjon av hele rammen, pluss tilleggsrente på det som er over grensen. Del kostnaden på trukket beløp. Effektiv årsrente = (1 + kvartalsrente)^4 − 1. Lav utnyttelse gir høy effektiv rente, fordi provisjonen fordeles på et lite beløp.',
      mal: '«Mal Lån», del C', sig: ['kassekreditt\\p{L}*', 'limit\\p{L}*', 'utnyttelsesgrad\\p{L}*', 'bevilgningsramme'],
      lik: ['nominell', 'terminbelop', 'realrente', 'x-kk-ramme'] },

    // ---------- Renteregning ----------
    'nv-belop': { g: 'rente',
      gjor: 'Diskonter beløpet: beløp / (1 + rente) opphøyd i antall år',
      naar: 'oppgaven spør hva ett fremtidig beløp er verdt i dag',
      slik: 'Nåverdi = beløp / (1 + rente)^år. I Excel: −NÅVERDI(rente; år; 0; beløp).',
      mal: '«Mal Rente», del A', sig: ['nåverdien av kr', 'om \\d+ år'],
      lik: ['fv-skift', 'nv-annuitet', 'arskostnad', 'x-enkel-rente'] },
    'fv-skift': { g: 'rente',
      gjor: 'Regn sluttverdien i to steg: først med den ene renten, så videre med den nye',
      naar: 'et beløp står til forrentning, og renten endres underveis',
      slik: 'Sluttverdi = beløp · (1 + første rente)^antall år med den · (1 + ny rente)^antall år med den. I oppgaven fra 2017: 5 000 · 1,05^4 · 1,07^6.',
      mal: '«Mal Rente», del A', sig: ['hvor mye kan du heve', 'de første \\d år', 'deretter stiger'],
      lik: ['nv-belop', 'nv-annuitet', 'x-snittrente', 'eff-rente'] },
    'nv-annuitet': { g: 'rente',
      gjor: 'Regn nåverdien av like årlige beløp (annuitet)',
      naar: 'oppgaven har like beløp hvert år i et bestemt antall år og spør om verdien i dag',
      slik: 'Markedsverdi = nåverdien av betalingene: −NÅVERDI(rente; antall år; beløp). Første beløp om ett år betyr etterskuddsannuitet, som er standard i funksjonen.',
      mal: '«Mal Rente», del B', sig: ['hvert år i \\d år', 'markedsverdien', 'første beløp kommer om ett år'],
      lik: ['nv-belop', 'fv-skift', 'arskostnad', 'x-sum-belop'] },
    arskostnad: { g: 'rente',
      gjor: 'Regn nåverdien av kostnadene, og gjør den om til et årlig beløp (annuitet) over levetiden',
      naar: 'oppgaven spør om årlig kostnad ved å eie noe, eller skal velge mellom maskiner med ulik levetid som skiftes ut regelmessig',
      slik: 'Nåverdi av kostnadene = kostpris + nåverdien av årlige kostnader − nåverdien av salgsverdien. Årskostnad = −AVDRAG(krav; levetid; nåverdi). Med ulik levetid kan ikke nåverdiene sammenlignes direkte. Velg lavest årskostnad.',
      mal: '«Mal Rente», del B, eller «Mal Prosjekt», del C, for flere maskiner', sig: ['årlige kostnaden', 'avskrivning og rentekostnader', 'skifter regelmessig ut', 'levetid\\p{L}*', 'hvilken maskin bør man anskaffe'],
      lik: ['x-lineaer-rente', 'nv-ir-to', 'levetid-en', 'payback'] },

    // ---------- Økonomisk levetid ----------
    'levetid-en': { g: 'levetid',
      gjor: 'Regn nåverdien for hver mulig levetid, med salgsverdien i siste år, og velg den høyeste',
      naar: 'oppgaven spør om optimal levetid for en engangsinvestering, altså uten gjenanskaffelse',
      slik: 'For levetid 1, 2, 3 og så videre: nåverdien av driften til og med det året, pluss nåverdien av salgsverdien i det året, minus investeringen. Velg levetiden med høyest nåverdi.',
      mal: '«Mal Levetid», del B', sig: ['engangsinvestering', 'ikke skal gjenanskaffes', 'optimal\\p{L}* (økonomisk\\p{L}* )?levetid\\p{L}*', 'økonomisk\\p{L}* (optimale )?levetid\\p{L}*'], ctx: ['salgsverdi\\p{L}*|utrangeringsverdi\\p{L}*'],
      lik: ['levetid-kjede', 'x-levetid-lengst', 'payback', 'arskostnad'] },
    'levetid-kjede': { g: 'levetid',
      gjor: 'Regn nåverdien for hver mulig levetid om til et årlig beløp (annuitet), og velg den høyeste',
      naar: 'eiendelen skal skiftes ut med en tilsvarende i all fremtid (investeringskjede, gjenanskaffelse)',
      slik: 'Regn nåverdien for hver mulig levetid som for en engangsinvestering. Gjør hver nåverdi om til en annuitet over sin levetid: −AVDRAG(krav; levetid; nåverdi). Velg levetiden med høyest annuitet. Den er ofte kortere enn for en engangsinvestering.',
      mal: '«Mal Levetid», del B', sig: ['i all fr[ae]mtid', 'skal gjenanskaffes', 'utskiftingsfrekvens\\p{L}*', 'investeringskjede', 'erstattes med en identisk', 'skiftes ut'], ctx: ['salgsverdi\\p{L}*|utrangeringsverdi\\p{L}*'],
      lik: ['levetid-en', 'x-levetid-lengst', 'payback', 'fisher', 'nv-ir'] },
    utskifting: { g: 'levetid',
      gjor: 'Sett opp kontantstrømmen for hvert alternativ over samme periode, og sammenlign nåverdiene',
      naar: 'oppgaven spør om en gammel maskin skal erstattes med en ny, og begge alternativene varer like lenge',
      slik: 'Sett opp «behold den gamle» og «kjøp ny» hver for seg over de samme årene, med alle inn- og utbetalinger som følger av valget, også salgsverdiene. Velg alternativet med høyest nåverdi. Det den gamle maskinen kostet, er sunk cost.',
      mal: '«Mal Prosjekt», del C', sig: ['erstatte den gamle maskinen', 'med en ny'],
      lik: ['levetid-kjede', 'levetid-en', 'payback', 'kritisk-salg', 'x-ir-hoyest'] },

    // ---------- Aksjer og portefølje ----------
    'forv-std': { g: 'port',
      gjor: 'Vei utfallene med sannsynlighetene: først forventningen, så de kvadrerte avvikene, og ta roten',
      naar: 'oppgaven ber om forventet avkastning, varians eller standardavvik for hver aksje, og avkastningen i hvert utfall er oppgitt',
      slik: 'Forventet avkastning = summen av sannsynlighet · avkastning. Varians = summen av sannsynlighet · (avkastning − forventning)². Standardavvik = roten av variansen.',
      mal: '«Mal Portefølje», del A', sig: ['forventet avkastning', 'standardavvik\\p{L}*', 'varians'],
      lik: ['kov-korr', 'forv-kurs', 'x-uvektet', 'dominans'] },
    'forv-kurs': { g: 'port',
      gjor: 'Regn hvert kursutfall om til avkastning (sluttkurs / startkurs − 1), og vei med sannsynlighetene',
      naar: 'oppgaven ber om forventet avkastning eller standardavvik, men tabellen viser kurser og ikke avkastning',
      slik: 'Avkastning i hvert utfall = sluttkurs / startkurs − 1. Deretter som vanlig: forventning = summen av sannsynlighet · avkastning, og standardavviket fra de kvadrerte avvikene.',
      mal: '«Mal Portefølje», del A', sig: ['forvente\\p{L}* avkastning', 'standardavvik\\p{L}*'], ctx: ['startkurs\\p{L}*|sluttkurs\\p{L}*|kursen', 'verdt \\d+'],
      lik: ['x-forv-kurs', 'kov-korr', 'obl-ytm', 'dominans'] },
    dominans: { g: 'port',
      gjor: 'Sammenlign forventet avkastning og standardavvik: én aksje er klart best bare når den er minst like god på begge',
      naar: 'oppgaven spør om én aksje er entydig best når du bare kan eie én',
      slik: 'En aksje dominerer når den har minst like høy forventet avkastning og minst like lavt standardavvik, og er bedre på minst én av dem. Har den ene både høyere avkastning og høyere risiko, avhenger valget av hvor mye risiko investoren tåler.',
      mal: '«Mal Portefølje», del A', sig: ['entydig', 'klart er å foretrekke', 'en av aksjene', 'hvilken vil du (velge|anbefale)'],
      lik: ['x-hoyest-forv', 'kov-korr', 'min-var', 'sys-risiko'] },
    'kov-korr': { g: 'port',
      gjor: 'Vei produktet av de to avvikene fra forventningen med sannsynlighetene, og del på begge standardavvikene',
      naar: 'oppgaven ber om kovarians og korrelasjon mellom aksjene',
      slik: 'Kovarians = summen av sannsynlighet · (avkastning A − forventning A) · (avkastning B − forventning B). Korrelasjon = kovarians / (standardavvik A · standardavvik B), og ligger mellom −1 og +1.',
      mal: '«Mal Portefølje», del A', sig: ['kovarians\\p{L}*', 'korrelasjon\\p{L}*'],
      lik: ['forv-std', 'kov-beta', 'min-var', 'div-gevinst'] },
    'port-to': { g: 'port',
      gjor: 'Vei forventningene med andelene, og regn variansen med andelene, begge variansene og kovariansen',
      naar: 'du eier begge aksjene, og oppgaven spør om porteføljens forventede avkastning og standardavvik',
      slik: 'Forventning = andel A · forventning A + andel B · forventning B. Varians = andel A² · varians A + andel B² · varians B + 2 · andel A · andel B · kovarians. Standardavvik = roten. Det blir lavere enn det veide snittet av standardavvikene når korrelasjonen er under +1.',
      mal: '«Mal Portefølje», del B (to aksjer) eller D (tre aksjer)', sig: ['portefølje\\p{L}*', 'andel\\p{L}*', 'like store andeler', '0,50?'],
      lik: ['x-std-snitt', 'min-var', 'risikofri', 'kov-korr'] },
    'port-kov0': { g: 'port',
      gjor: 'Vei forventningene med andelene. Variansen er andel² · varians for hver aksje, uten kovariansledd',
      naar: 'oppgaven sier at aksjene er ukorrelerte (kovarians og korrelasjon er 0) og spør om en portefølje',
      slik: 'Forventning = andel A · forventning A + andel B · forventning B. Med kovarians 0 faller siste ledd bort: varians = andel A² · varians A + andel B² · varians B. Standardavviket blir klart lavere enn det veide snittet av standardavvikene.',
      mal: '«Mal Portefølje», del B', sig: ['kovarians\\p{L}* og korrelasjon\\p{L}* (mellom aksjenes avkastning )?er 0', 'ikke (er )?korrelert', 'korrelasjonskoeffisient\\p{L}* er 0', 'helt ulike (markeder|næringer|bransjer)', 'helt forskjellige bransjer', 'likeveid portefølje', '\\d+\\s?% X og \\d+\\s?% Y'],
      lik: ['x-std-snitt', 'risikofri', 'dominans', 'kov-korr', 'kov-beta'] },
    'min-var': { g: 'port',
      gjor: 'Bruk formelen for andelen som gir lavest varians: (σB² − kov) / (σA² + σB² − 2 · kov)',
      naar: 'oppgaven spør hvilke andeler som gir lavest mulig standardavvik',
      slik: 'Andel A = (varians B − kovarians) / (varians A + varians B − 2 · kovarians), og andel B = 1 − andel A. Med kovarians 0 blir det varians B / (varians A + varians B): mest i aksjen med lavest varians.',
      mal: '«Mal Portefølje», del B', sig: ['minimere', 'hvilken andel'],
      lik: ['x-alt-lavest', 'port-kov0', 'dominans', 'x-5050'] },
    risikofri: { g: 'port',
      gjor: 'Vei avkastningene med andelene, og gang aksjens standardavvik med andelen i aksjen',
      naar: 'en del av pengene plasseres risikofritt og resten i én aksje',
      slik: 'Forventning = andel risikofritt · risikofri rente + andel i aksjen · aksjens forventning. Den risikofrie plasseringen har standardavvik 0 og kovarians 0, så porteføljens standardavvik = andel i aksjen · aksjens standardavvik.',
      mal: '«Mal Portefølje», del C', sig: ['risikofritt', 'risikofri rente', 'resten i aksje'],
      lik: ['wacc', 'min-var', 'kov-beta', 'dominans', 'sys-risiko'] },
    'div-gevinst': { g: 'port',
      gjor: 'Vis til korrelasjonen: jo nærmere +1, desto mindre faller risikoen når aksjene kombineres',
      naar: 'oppgaven spør hvorfor gevinsten ved å eie begge aksjene er liten eller stor',
      slik: 'Regn korrelasjonen. Ligger den nær +1, svinger aksjene i takt, og porteføljens standardavvik blir nesten det veide snittet av standardavvikene. Jo lavere korrelasjon, desto større diversifikasjonsgevinst.',
      mal: '«Mal Portefølje», del A og B', sig: ['diversifikasjonsgevinst\\p{L}*', 'beskjeden', 'hvorfor'],
      lik: ['sys-risiko', 'dominans', 'x-div-forv', 'min-var'] },
    'sys-risiko': { g: 'port',
      gjor: 'Bruk kapitalverdimodellen: lik forventet avkastning betyr lik beta, så forskjellen er usystematisk risiko',
      naar: 'oppgaven sier at aksjene er riktig priset etter kapitalverdimodellen, og spør hvilken type risiko som forklarer en forskjell',
      slik: 'I kapitalverdimodellen gir bare systematisk risiko (beta) høyere forventet avkastning. Har to aksjer samme forventede avkastning, har de samme beta. Da må forskjellen i standardavvik være usystematisk risiko, som kan diversifiseres bort.',
      mal: '«Mal Portefølje», del E', sig: ['kapitalverdimodellen', 'usystematisk', 'systematisk'],
      lik: ['div-gevinst', 'kov-beta', 'dominans', 'x-std-sys'] },
    'kov-beta': { g: 'port',
      gjor: 'Snu formelen for beta: kovarians = beta · markedets varians',
      naar: 'oppgaven ber om kovariansen mellom en aksje og markedsporteføljen, og beta og markedets standardavvik er oppgitt',
      slik: 'Beta = kovarians med markedet / markedets varians. Altså kovarians = beta · markedets standardavvik². Husk å kvadrere standardavviket.',
      mal: '«Mal Portefølje», del E', sig: ['kovariansen', 'markedsporteføljens avkastning'], ctx: ['markedsporteføljens standardavvik', 'aksjebeta'], vis: true,
      lik: ['kov-korr', 'wacc', 'x-beta-std', 'sys-risiko'] },

    // ---------- WACC og skatt ----------
    wacc: { g: 'skatt',
      gjor: 'Finn egenkapitalkravet med kapitalverdimodellen, og vei det sammen med gjeldsrenten etter skatt',
      naar: 'oppgaven ber om WACC, også kalt veid totalavkastningskrav eller veid totalkapitalkostnad',
      slik: 'Egenkapitalkrav = risikofri rente + beta · (markedsavkastning − risikofri rente). WACC = egenkapitalkrav · egenkapitalandel + lånerente · (1 − skattesats) · gjeldsandel. Er forholdet mellom gjeld og egenkapital 1/1, er andelene 50 % hver.',
      mal: '«Mal WACC og skatt», del A', sig: ['WACC', 'veide \\p{L}+', 'totalkapitalkostnad\\p{L}*', 'totalavkastningskrav\\p{L}*', 'totalkapitalavkastningskrav\\p{L}*', 'egenkapitalbeta', 'risikofri rente', 'markedsavkastning\\p{L}*'], ctx: ['aksjebeta|egenkapitalbeta', 'risikofri rente', 'markedsavkastning\\p{L}*|markedsportefølje\\p{L}*', 'gjeldsandel\\p{L}*|egenkapitalandel\\p{L}*|\\d+\\s?% (egenkapital|gjeld)'],
      lik: ['x-wacc-snitt', 'x-wacc-uten-skatt', 'fisher', 'realrente', 'kov-beta'] },
    'nv-skatt': { g: 'skatt',
      gjor: 'Regn kontantstrømmen etter skatt uten avskrivninger, og legg til nåverdien av skattebesparelsen på saldoavskrivningene',
      naar: 'oppgaven ber om nåverdi etter skatt, og anleggsmidlene saldoavskrives',
      slik: 'Kontantstrøm fra driften etter skatt = (innbetalinger − betalbare kostnader) · (1 − skattesats). Investering og arbeidskapital skattlegges ikke. Legg til nåverdien av spart skatt på avskrivningene: investering · saldosats · skattesats / (krav + saldosats). Diskonter med WACC.',
      mal: '«Mal WACC og skatt», del B til D', sig: ['nåverdi etter skatt', 'saldometoden'], ctx: ['saldo\\p{L}*', 'skattesats\\p{L}*', 'arbeidskapital\\p{L}*'],
      lik: ['nv-ir', 'x-skatt-avskr', 'x-skatt-slutt', 'wacc'] },
    'salg-saldo': { g: 'skatt',
      gjor: 'Legg til nåverdien av salgssummen, og trekk fra nåverdien av avskrivningene som går tapt',
      naar: 'anleggsmidlene selges ved levetidens slutt, og salget skal behandles «på den skattemessig gunstigste måten»',
      slik: 'Salgssummen skrives ned på saldoen i stedet for å skattlegges med en gang. Endring i nåverdi = salgssum / (1 + krav)^år − salgssum · saldosats · skattesats / (krav + saldosats) / (1 + krav)^år.',
      mal: '«Mal WACC og skatt», del D', sig: ['skattemessig gunstigste måten?', 'salgsverdi\\p{L}*', 'hvordan endres nåverdien'],
      lik: ['x-salg-skatt', 'kritisk-salg', 'nv-ekstra-aar', 'x-salg-brutto'] },

    // ---------- Vanlige feilgrep: bare svaralternativer ----------
    'x-res-nv': { gjor: 'Regn nåverdien av det årlige resultatet etter avskrivninger',
      aldri: 'Resultatet er ikke kontantstrøm. Avskrivninger er ingen utbetaling, mens investeringen og arbeidskapitalen er det.' },
    'x-ir-hoyest': { gjor: 'Velg alternativet med høyest internrente',
      aldri: 'Høyest internrente er ikke det samme som mest verdi. Når bare ett alternativ kan velges, avgjør nåverdien.' },
    'x-payback-kortest': { gjor: 'Velg alternativet med kortest tilbakebetalingstid',
      aldri: 'Tilbakebetalingstiden ser bort fra rente og fra alt som kommer etter at investeringen er tjent inn. Den kan ikke avgjøre valget.' },
    'x-kupong-kurs': { gjor: 'Del den årlige kupongen på kursen',
      aldri: 'Kupong delt på kurs er direkteavkastningen. Den tar ikke med kursgevinsten eller kurstapet frem til forfall, og den er ikke en kurs.' },
    'x-terminrente-laan': { gjor: 'Del årsrenten på antall terminer i året',
      aldri: 'Det gir renten per termin på et lån. Terminrenten i en rentekurve er renten mellom to fremtidige tidspunkter, og den regnes fra spotrentene.' },
    'x-laan-delt': { gjor: 'Del lånebeløpet på antall måneder, og legg til renten for måneden',
      aldri: 'Det er betalingen på et serielån. Et annuitetslån har samme terminbeløp hver gang, og det regnes med AVDRAG.' },
    'x-gebyr-prosent': { gjor: 'Regn gebyrene om til prosent av lånet, og legg dem til den nominelle renten',
      aldri: 'Gebyrer og provisjoner kan ikke legges rett til renten. De betales på andre tidspunkter og av andre beløp enn renten, så effektiv rente må regnes av de faktiske betalingene.' },
    'x-kk-ramme': { gjor: 'Legg sammen rente og provisjon, del på hele kredittrammen, og regn om til år',
      aldri: 'Kostnaden skal måles mot det du faktisk har lånt, altså trukket beløp. Deler du på hele rammen, ser en lite brukt kassekreditt billigere ut enn den er.' },
    'x-restgjeld-sum': { gjor: 'Trekk summen av terminbeløpene du har betalt, fra lånebeløpet',
      aldri: 'Terminbeløpene inneholder renter. Bare avdragene reduserer gjelden, så restgjelden er høyere enn dette.' },
    'x-gjeld-delt': { gjor: 'Del gjelden på det nye terminbeløpet',
      aldri: 'Da ser du bort fra rentene som løper underveis. Det tar lengre tid enn gjeld delt på terminbeløp.' },
    'x-nominell-lavest': { gjor: 'Velg lånet med lavest nominell rente',
      aldri: 'Nominell rente tar ikke med gebyrene og heller ikke hvor ofte renten betales. Sammenlign effektiv rente.' },
    'x-sum-lavest': { gjor: 'Velg lånet der summen av alle betalinger er lavest',
      aldri: 'Summen ser bort fra når beløpene betales. Et lån som betales raskt ned, får lav sum uten å være billigere.' },
    'x-real-minus': { gjor: 'Trekk inflasjonen fra den nominelle renten',
      aldri: 'Det er bare en tilnærming, og den ser bort fra skatten. Rentene gir skattefradrag, så skatten må trekkes fra først.' },
    'x-enkel-rente': { gjor: 'Trekk rente · antall år · beløp fra beløpet',
      aldri: 'Det er enkel rente. Renteregningen i faget bruker rentes rente, så beløpet deles på (1 + rente) opphøyd i antall år.' },
    'x-snittrente': { gjor: 'Bruk gjennomsnittet av de to rentene i alle årene',
      aldri: 'Rentene gjelder i hver sin periode og i ulikt antall år. Regn hver periode for seg, og gang sammen.' },
    'x-sum-belop': { gjor: 'Gang det årlige beløpet med antall år',
      aldri: 'Da teller en krone om seks år like mye som en krone i dag. Beløpene må diskonteres.' },
    'x-lineaer-rente': { gjor: 'Legg lineær avskrivning sammen med rente av hele kostprisen',
      aldri: 'Det gir for høy rentekostnad, fordi kapitalen som er bundet, faller år for år. Annuiteten gir riktig årlig kostnad.' },
    'x-levetid-lengst': { gjor: 'Behold eiendelen så lenge den årlige kontantstrømmen er positiv',
      aldri: 'Du må også regne med salgsverdien du gir opp ved å vente. Et år til lønner seg bare når årets kontantstrøm pluss ny salgsverdi er verdt mer enn salgsverdien i dag med ett års rente.' },
    'x-uvektet': { gjor: 'Ta gjennomsnittet og standardavviket av tallene i tabellen, uten sannsynlighetene',
      aldri: 'Utfallene har ulik sannsynlighet. Et vanlig gjennomsnitt behandler dem som like sannsynlige.' },
    'x-forv-kurs': { gjor: 'Regn forventet sluttkurs og standardavviket til kursene',
      aldri: 'Oppgaven spør om avkastning. Standardavviket til kursene er i kroner og kan ikke sammenlignes mellom aksjer med ulik kurs.' },
    'x-hoyest-forv': { gjor: 'Velg aksjen med høyest forventet avkastning',
      aldri: 'Da ser du bort fra risikoen. En aksje er bare entydig best når den også har lavest standardavvik.' },
    'x-std-snitt': { gjor: 'Vei forventningene med andelene, og vei standardavvikene på samme måte',
      aldri: 'Det veide snittet av standardavvikene gjelder bare når korrelasjonen er +1. Ellers er porteføljens standardavvik lavere, og variansen må regnes med kovariansen.' },
    'x-alt-lavest': { gjor: 'Plasser alt i aksjen med lavest standardavvik',
      aldri: 'Når aksjene er ukorrelerte eller svakt korrelerte, gir en blanding lavere risiko enn den tryggeste aksjen alene. Regn andelen med formelen.' },
    'x-5050': { gjor: 'Del likt, med 50 % i hver aksje',
      aldri: 'Lik fordeling gir bare lavest risiko når aksjene har samme varians. Ellers skal det være mest i den tryggeste.' },
    'x-div-forv': { gjor: 'Vis at aksjene har omtrent lik forventet avkastning',
      aldri: 'Diversifikasjon handler om risiko, ikke om forventet avkastning. Det som avgjør, er hvor likt aksjene svinger.' },
    'x-std-sys': { gjor: 'Si at aksjen med høyest standardavvik har mest systematisk risiko',
      aldri: 'Standardavviket måler total risiko. Systematisk risiko måles med beta, og den vises i forventet avkastning, ikke i standardavviket.' },
    'x-beta-std': { gjor: 'Gang beta med markedets standardavvik',
      aldri: 'Beta er kovariansen delt på markedets varians, ikke på standardavviket. Standardavviket må kvadreres.' },
    'x-wacc-snitt': { gjor: 'Ta gjennomsnittet av egenkapitalkravet og lånerenten',
      aldri: 'Kravene skal vektes med andelene egenkapital og gjeld, og gjeldsrenten skal være etter skatt.' },
    'x-wacc-uten-skatt': { gjor: 'Vei egenkapitalkravet og lånerenten før skatt med andelene',
      aldri: 'Rentene gir skattefradrag. Gjeldsrenten skal ganges med (1 − skattesats) når kontantstrømmen er etter skatt.' },
    'x-skatt-avskr': { gjor: 'Regn nåverdien av årsresultatet etter skatt, der avskrivningene er trukket fra som en kostnad',
      aldri: 'Årsresultatet er ikke kontantstrøm. Avskrivninger er ingen utbetaling og skal ikke trekkes fra. De er bare med gjennom skatten de sparer, og investeringen og arbeidskapitalen kommer i tillegg.' },
    'x-skatt-slutt': { gjor: 'Regn nåverdien før skatt, og gang den med (1 − skattesats)',
      aldri: 'Investeringen og arbeidskapitalen skattlegges ikke, og avskrivningene gir fradrag over tid. Skatten må regnes inn i kontantstrømmen år for år.' },
    'x-salg-skatt': { gjor: 'Legg til nåverdien av salgssummen etter skatt: salgssum · (1 − skattesats)',
      aldri: 'Salgssummen skattlegges ikke direkte når den skrives ned på saldoen. Skatten kommer som lavere avskrivninger i årene etter, og nåverdien av det er mindre.' },
    'x-salg-brutto': { gjor: 'Legg til nåverdien av hele salgssummen, uten noe fradrag',
      aldri: 'Da mangler skatteeffekten. Salgssummen reduserer saldoen, og bedriften mister avskrivninger den ellers ville fått.' },
  };

  const deler = {};
  const put = (key, parts) => parts.split(' ').forEach((p) => { deler[p] = key; });
  put('nv-ir', '2025-1a 2023-1a 2022-1a 2018-1a 2017-2a');
  put('nv-ir-to', '2024-1a 2020-1a 2017-4a');
  put('fisher', '2024-1b 2021-1b 2020-1b 2019-1d 2017-4d 2017-4e 2016-1e');
  put('rangering', '2019-1c 2017-4c 2016-1d');
  put('kritisk-salg', '2023-1b 2020-1c 2018-1c');
  put('kritisk-faste', '2018-1b');
  put('kritisk-mengde', '2017-2b');
  put('folsomhet', '2016-1f');
  put('lik-annuitet', '2023-1c 2021-1c 2020-1d 2017-2c');
  put('maks-pris', '2025-1b');
  put('nv-ekstra-aar', '2022-1c');
  put('payback', '2022-1b 2016-1c');
  put('obl-kurs', '2025-2a 2025-2c');
  put('obl-kurs-spot', '2024-2a');
  put('obl-ytm', '2025-2b 2024-2c');
  put('obl-durasjon', '2025-2d 2024-2b');
  put('terminrente', '2024-2d');
  put('terminbelop', '2023-2a 2022-2a 2018-2a');
  put('split', '2023-2b 2022-2b 2017-1e');
  put('eff-rente', '2025-3a 2025-3c 2023-2c 2022-2c 2021-2b 2021-2e 2019-2a 2018-2c 2018-2d 2017-1f');
  put('nominell', '2025-3b');
  put('restgjeld', '2023-2d 2022-2d 2021-2c 2019-2b 2018-2b');
  put('perioder', '2023-2e 2022-2e');
  put('kurs-laan', '2021-2d 2019-2c');
  put('velg-laan', '2018-2e');
  put('realrente', '2023-2g');
  put('kassekreditt', '2019-2d');
  put('nv-belop', '2017-1a');
  put('fv-skift', '2017-1b');
  put('nv-annuitet', '2017-1d');
  put('arskostnad', '2025-3d 2017-1c');
  put('levetid-en', '2020-2a 2018-3a 2017-3a 2016-2b');
  put('levetid-kjede', '2020-2b 2018-3b 2017-3b 2016-2c');
  put('utskifting', '2016-2a');
  put('forv-std', '2023-3a 2022-3b 2020-3a 2016-4b');
  put('forv-kurs', '2025-4a 2024-3a 2024-3b');
  put('dominans', '2025-4b 2023-3b 2022-3c 2020-3b');
  put('kov-korr', '2022-3d 2020-3c');
  put('port-to', '2025-4c 2022-3e 2020-3d');
  put('port-kov0', '2024-3d 2023-3c 2021-3b 2016-4c');
  put('min-var', '2023-3d');
  put('risikofri', '2021-3c');
  put('div-gevinst', '2025-4d 2022-3f');
  put('sys-risiko', '2024-3c');
  put('kov-beta', '2019-3c');
  put('wacc', '2025-5a 2024-4a 2022-4a 2021-4a 2018-4a 2017-2d');
  put('nv-skatt', '2025-5b 2023-4b 2022-4b 2020-4b 2017-2e');
  put('salg-saldo', '2024-4c 2023-4c');

  // ---------- Feller i teksten: hvilke opplysninger skal ikke med i kontantstrømmen ----------
  // fellerTyper[nøkkel]  navn, regel (hvorfor), ord (hva det kjennes på i teksten). ut: true = skal ikke med. Uten ut = skal med.
  // feller[oppgave]      liste av opplysninger som kan merkes: t = ordrett utdrag av oppgaveteksten (må ligge i ett avsnitt eller én tabellcelle
  //                      og finnes nøyaktig én gang), k = type, h = forklaringen for akkurat denne opplysningen.
  //                      Hver tekst har minst én felle og minst to opplysninger som skal med. Fasiten følger løsningsforslaget til oppgaven.
  const fellerTyper = {
    sunk: { ut: true, navn: 'Sunk cost',
      regel: 'Penger som er brukt eller bundet før beslutningen tas, er de samme enten prosjektet starter eller ikke. De skal ikke med.',
      ord: '«har kostet», «har beløpt seg til», «ble kjøpt inn for … år siden», eller en kontrakt som allerede er inngått' },
    felles: { ut: true, navn: 'Fordelt felleskostnad',
      regel: 'Kostnader hovedkontoret fordeler på prosjektet, påløper uansett. Bare den delen prosjektet selv skaper, er en merkostnad.',
      ord: '«fordelte kostnader fra hovedkontoret», «må bære en andel av», «belastes med indirekte kostnader», eller faste kostnader per enhet' },
    avskr: { ut: true, navn: 'Avskrivning',
      regel: 'Avskrivninger er ingen utbetaling. Investeringen er allerede med i år 0. Etter skatt kommer avskrivningene bare inn gjennom skatten de sparer.',
      ord: 'en linje med avskrivninger i et resultatbudsjett, eller faste kostnader som «består av avskrivninger»' },
    uansett: { ut: true, navn: 'Det bedriften har uansett',
      regel: 'Inntekter og kostnader som er der fra før, er like med og uten prosjektet. Beløpet brukes bare til å regne ut endringen, og bare endringen skal med.',
      ord: '«i dag», «nå», «de siste årene», eller lønnen til en som allerede er ansatt' },
    gratis: { ut: true, navn: 'Verdi bedriften ikke får betalt for',
      regel: 'Bare beløp bedriften faktisk mottar eller betaler, er kontantstrøm. En markedsverdi uten betaling gir ingen innbetaling.',
      ord: '«overtar gratis», «uten betaling», «markedsverdien vil være»' },
    alt: { navn: 'Alternativkostnad',
      regel: 'Inntekt bedriften gir opp ved å starte prosjektet, er en kostnad for prosjektet, selv om det aldri kommer en faktura.',
      ord: '«et lokale som i dag er utleid», «tapt leieinntekt»' },
    andre: { navn: 'Virkning på andre produkter',
      regel: 'Endrer prosjektet salget av andre produkter, skal endringen i dekningsbidrag med: tapt dekningsbidrag som kostnad, økt dekningsbidrag som inntekt.',
      ord: '«gå ut over salget av», «skape mer interesse for selskapets øvrige produkter»' },
    mer: { navn: 'Merkostnad',
      regel: 'Kostnader som bare kommer hvis prosjektet starter, skal med. Er det en økning i noe bedriften har fra før, er det økningen som skal med.',
      ord: '«øker til», «høyere enn de er nå», «tilskrives prosjektet direkte», «må ansettes»' },
    ak: { navn: 'Arbeidskapital',
      regel: 'Penger som bindes i lager og kundefordringer, er en utbetaling når de bindes og en innbetaling når de frigjøres. Økt leverandørgjeld trekker ned.',
      ord: '«arbeidskapitalen vil utgjøre … % av omsetningen», «lageret må økes», «kundefordringene vil øke»' },
    inv: { navn: 'Investering og salgsverdi',
      regel: 'Kjøp av anleggsmidler, installasjon som aktiveres, og det anleggsmidlene faktisk selges for, er kontantstrøm.',
      ord: '«må anskaffe», «installasjonskostnader», «kan selges for»' },
  };
  const feller = {
    '2025-1': [
      { t: 'anskaffe anleggsmidler for 4 000 000', k: 'inv', h: 'Investeringen er utbetalingen i år 0.' },
      { t: 'avskrivninger på 1 000 000', k: 'avskr', h: 'Halvparten av de faste kostnadene i tabellen er avskrivninger. Investeringen på 4 000 000 er allerede med i år 0.' },
      { t: 'fordelte faste kostnader fra hovedkontoret på 1 000 000', k: 'felles', h: 'Den andre halvparten av de faste kostnadene i tabellen er fordelt fra hovedkontoret og påløper uansett. Ingenting av raden «Faste kostnader» skal dermed med.' },
      { t: 'andre faste kostnader som ikke er med i oppstillingen over på 800 000 årlig', k: 'mer', h: 'Dette er de eneste faste kostnadene prosjektet selv fører til: 800 000 hvert år.' },
      { t: 'arbeidskapitalen vil utgjøre 15 % av omsetningen', k: 'ak', h: 'Arbeidskapitalen bindes året før omsetningen kommer: 525 000 i år 0, og alt frigjøres til slutt.' },
    ],
    '2025-5': [
      { t: 'Utviklingskostnadene har beløpt seg til 1 500 000', k: 'sunk', h: 'Pengene er brukt før beslutningen om lansering og kommer ikke tilbake om prosjektet droppes.' },
      { t: 'arbeidskapitalen vil øke med 1 000 000 ved oppstart', k: 'ak', h: 'Utbetaling på 1 000 000 i år 0 og 100 000 til i år 1. Alt frigjøres i år 5.' },
      { t: 'Betalbare faste kostnader er budsjettert til 1 020 000 årlig', k: 'mer', h: 'Betalbare kostnader som følger av prosjektet.' },
      { t: 'Fast enh k', k: 'felles', h: 'De faste kostnadene på 10 per enhet i kalkylen for det gamle produktet er fordelt og forsvinner ikke når salget faller. Tapet per enhet er dekningsbidraget, 45 − 20 = 25, ikke resultatet på 15.' },
      { t: 'salget av det eksisterende produktet vil falle med 25 000 enheter i år 1 og 20 000 enheter i år 2', k: 'andre', h: 'Tapt dekningsbidrag: 25 000 · 25 = 625 000 i år 1 og 20 000 · 25 = 500 000 i år 2. Løsningsforslaget til 2025 bygger på en annen variant av oppgaven og har ikke med dette.' },
    ],
    '2024-1': [
      { t: 'Maskin A koster 10 000 000 og maskin B koster 13 000 000', k: 'inv', h: 'Kjøpet av maskinen er utbetalingen i år 0.' },
      { t: 'Arbeidskapital er 900 000', k: 'ak', h: 'Ut i år 0 og tilbake i år 5, for begge maskinene.' },
      { t: 'Betalbare faste kostnader', k: 'mer', h: 'Betalbare kostnader er kontantstrøm: 1 000 000 hvert år.' },
      { t: 'Avskrivninger', k: 'avskr', h: 'Resultatbudsjettet trekker fra avskrivninger. Kontantstrømmen fra driften er driftsresultat pluss avskrivninger: 3 000 000 for A og 3 800 000 for B.' },
    ],
    '2024-4': [
      { t: 'Installasjonskostnadene for maskinene er beregnet til 500 000', k: 'inv', h: 'Beløpet aktiveres sammen med maskinene. Investeringen og avskrivningsgrunnlaget er 15 500 000.' },
      { t: 'arbeidskapitalen vil utgjøre 25 % av omsetningen', k: 'ak', h: 'Bindes året før omsetningen kommer: 1 300 000 i år 0.' },
      { t: 'Hennes lønn er 650 000 årlig', k: 'uansett', h: 'Spesialisten er ansatt og lønnes uansett. Det prosjektet koster, er de to som må ansettes for å gjøre jobben hennes.' },
      { t: 'samlet lønnskostnad for disse er 1 000 000 årlig', k: 'mer', h: 'De to midlertidig ansatte er merkostnaden: 1 000 000 i år 1 og 2.' },
      { t: 'markedsføringskostnadene blir 1 500 000 det første året', k: 'mer', h: 'Markedsføringen kommer bare hvis prosjektet starter.' },
      { t: 'prosjektet skaper bare 50 % av disse kostnadene', k: 'mer', h: 'Bare halvparten av de 1 000 000 hovedkontoret belaster, altså 500 000, er kostnader prosjektet skaper. Resten er fordelt og skal ikke med.' },
    ],
    '2023-4': [
      { t: 'de siste årene har salget ligget konstant på 100 000 enheter', k: 'uansett', h: 'De 100 000 enhetene selges også uten utvidelsen. Bare økningen skal med: 300 000, 400 000, 500 000, 500 000 og 400 000 enheter.' },
      { t: 'Utstyret må gjennomgå et større vedlikehold i år 4', k: 'mer', h: 'Vedlikeholdet på 3 500 000 er en utbetaling i år 4.' },
      { t: 'Andre betalbare faste kostnader er budsjettert til 2 500 000 årlig', k: 'mer', h: 'Betalbare kostnader som følger av utvidelsen.' },
      { t: 'prosjektet må bære en andel av selskapets indirekte faste kostnader', k: 'felles', h: 'De 500 000 er en fordeling av kostnader selskapet har uansett. Løsningsforslaget tar dem ikke med.' },
      { t: 'arbeidskapitalen vil utgjøre 20 % av omsetningen', k: 'ak', h: 'Regnes av den økte omsetningen: 2 880 000 bindes i år 0.' },
    ],
    '2022-1': [
      { t: 'Betalbare faste kostnader til drift av resepsjon, vedlikehold osv. er 2 000 000 årlig', k: 'uansett', h: 'Hotellet har disse kostnadene også uten nabobygget. Bare økningen på 500 000 skal med.' },
      { t: 'leie et nabobygg for 800 000 årlig', k: 'mer', h: 'Leien betales bare hvis hotellet utvider.' },
      { t: 'denne oppgraderingen er beregnet å koste 11 000 000', k: 'inv', h: 'Oppgraderingen er investeringen i år 0.' },
      { t: 'de faste kostnadene øker til 2 500 000 årlig', k: 'mer', h: 'Økningen fra 2 000 000 til 2 500 000, altså 500 000 per år, er merkostnaden.' },
    ],
    '2021-4': [
      { t: 'anleggsmidlene kan selges for 850 000 ved levetidens slutt', k: 'inv', h: 'Salgssummen er en innbetaling i år 5.' },
      { t: 'leieinntekt på 225 000 i år 1', k: 'alt', h: 'Lokalet kan ikke leies ut lenger. Tapt leie er 225 000 i år 1 og øker med 2 % i året.' },
      { t: 'Hennes lønn er nå 550 000 årlig', k: 'uansett', h: 'Hun er allerede ansatt. Bare lønnsøkningen på 150 000 kommer av prosjektet.' },
      { t: 'lønnen hennes øke til 700 000 årlig', k: 'mer', h: 'Økningen fra 550 000 til 700 000, altså 150 000 per år, er merkostnaden.' },
      { t: 'Omsetningen av disse produktene er i dag 4 millioner årlig', k: 'uansett', h: 'Dagens omsetning har bedriften uansett. Bare økningen på 400 000 skal med.' },
      { t: 'omsetningen av disse produktene kan øke til 4 400 000 årlig', k: 'andre', h: 'Økt omsetning 400 000 med dekningsgrad 30 % gir 120 000 mer i dekningsbidrag hvert år.' },
    ],
    '2020-4': [
      { t: 'undersøkelsen skal kose 300 000', k: 'sunk', h: 'Kontrakten er inngått, så beløpet må betales enten produktet lanseres eller ikke. At fakturaen ikke har kommet, endrer ikke det.' },
      { t: 'betalbare faste kostnadene vil være 1 000 000 høyere årlig enn de er nå', k: 'mer', h: 'Økningen er merkostnaden: 1 000 000 per år.' },
      { t: '50 % tilskrives prosjektet direkte', k: 'mer', h: 'Halvparten av de indirekte kostnadene, 500 000 per år, skapes av prosjektet.' },
      { t: 'den øvrige andelen er fordelte kostnader fra hovedkontoret', k: 'felles', h: 'Den andre halvparten, 500 000 per år, påløper uansett.' },
      { t: 'arbeidskapitalen vil utgjøre 15 % av omsetningen', k: 'ak', h: 'Bindes året før omsetningen kommer: 900 000 i år 0.' },
    ],
    '2019-3': [
      { t: 'et lokale som i dag er utleid for 800 000 årlig', k: 'alt', h: 'Leieinntekten faller bort hvis produktet lanseres: 800 000 per år i tapt leie.' },
      { t: 'Faste kostnader i dag er 500 000 årlig', k: 'uansett', h: 'Disse kostnadene har bedriften uansett. Bare økningen på 500 000 skal med.' },
      { t: 'disse kostnadene vil øke til 1 000 000 årlig', k: 'mer', h: 'Økningen fra 500 000 til 1 000 000, altså 500 000 per år, er merkostnaden.' },
      { t: '25 % tilskrives prosjektet direkte', k: 'mer', h: 'En firedel av de indirekte kostnadene, 125 000 per år, skapes av prosjektet.' },
      { t: 'den øvrige andelen er fordelte kostnader fra hovedkontoret', k: 'felles', h: 'De resterende 375 000 per år påløper uansett.' },
      { t: 'arbeidskapitalen vil utgjøre 15 % av omsetningen', k: 'ak', h: 'Bindes året før omsetningen kommer: 825 000 i år 0.' },
    ],
    '2018-4': [
      { t: 'installasjonskostnader og frakt på 1 000 000', k: 'inv', h: 'Aktiveres sammen med maskinen. Investeringen og avskrivningsgrunnlaget er 11 000 000.' },
      { t: 'leverandørgjelden vil øke med 500 000', k: 'ak', h: 'Arbeidskapitalen er lager 1 000 000 pluss kundefordringer 750 000 minus leverandørgjeld 500 000, altså 1 250 000.' },
      { t: 'for tiden er utleid for en leie på 500 000 årlig', k: 'alt', h: 'Leieinntekten faller bort hvis maskinen kjøpes: 500 000 per år i tapt leie.' },
      { t: 'Maskinen vil kreve en stor overhaling etter 3 år', k: 'mer', h: 'Overhalingen på 750 000 er en utbetaling i år 3.' },
      { t: 'Lønnen hennes er 500 000 pr. år', k: 'uansett', h: 'Mekanikeren er ansatt og lønnes uansett. Merkostnaden er lønnen til den som må erstatte henne.' },
      { t: 'Det må eventuelt ansettes en erstatning for henne, til de samme lønnsbetingelser', k: 'mer', h: 'Erstatteren koster 500 000 per år, og den kostnaden kommer bare hvis prosjektet starter.' },
    ],
    '2017-2': [
      { t: 'arbeidskapitalen økes med kr 2 000 000', k: 'ak', h: 'Ut i år 0 og tilbake i år 5.' },
      { t: 'Betalbare faste driftskostnader vil bli kr 500 000 pr. år', k: 'mer', h: 'Kostnadene kommer bare hvis prosjektet starter.' },
      { t: 'markedsføringskostnadene vil bli kr 500 000 pr. år', k: 'mer', h: 'Markedsføringen kommer bare hvis prosjektet starter.' },
      { t: 'markedsverdien på dette tidspunktet vil være kr 1 500 000', k: 'gratis', h: 'Grunneieren overtar anleggsmidlene uten å betale. Bedriften får ingen innbetaling i år 5. Verdien brukes først når avtalen skal reforhandles i c).' },
    ],
    '2016-2': [
      { t: 'ble kjøpt inn for 6 år siden til en pris på 1 millioner kr', k: 'sunk', h: 'Det den gamle maskinen kostet, er betalt for lenge siden og er likt i begge alternativene.' },
      { t: 'vurderer nå å selge denne for 200 000 kr', k: 'inv', h: 'Kjøpes den nye maskinen, selges den gamle for 200 000 i dag. Det er en innbetaling i år 0 i alternativet «kjøp ny».' },
      { t: 'den da kan selges for 50 000 kr', k: 'inv', h: 'Beholdes den gamle maskinen, gir den 50 000 i år 6.' },
      { t: 'ytterligere 150 000 kr til installasjon', k: 'inv', h: 'Installasjonen er en utbetaling i år 0 hvis den nye maskinen kjøpes.' },
    ],
    '2016-3': [
      { t: 'Sykkelen har kostet 500 000 å utvikle', k: 'sunk', h: 'Utviklingen er betalt før beslutningen om lansering.' },
      { t: 'arbeidskapitalen vil utgjøre 20 % av omsetningen', k: 'ak', h: 'Bindes året før omsetningen kommer: 880 000 i år 0.' },
      { t: 'Det er budsjettert med en lønn på kr 550 000 årlig', k: 'uansett', h: 'Stillingen fylles av en som allerede er ansatt og lønnet. Bare lønnsøkningen kommer av prosjektet.' },
      { t: 'lønnsøkning på kr 200 000', k: 'mer', h: 'Lønnsøkningen på 200 000 per år er merkostnaden.' },
      { t: 'Halvparten av disse kostnadene oppstår pga. prosjektet', k: 'mer', h: 'Bare halvparten av de 500 000 prosjektet belastes med, altså 250 000, er en merkostnad. Resten er fordelt og skal ikke med.' },
      { t: 'anleggsmidlene kan selges for 800 000 kr', k: 'inv', h: 'Salgssummen er en innbetaling i år 5.' },
    ],
  };


  O.kjenn = { typer, oppgaver, grep, deler, fellerTyper, feller };
})(typeof globalThis !== 'undefined' ? globalThis : this);
