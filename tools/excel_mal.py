"""Malfanene i eksamensboka (excel/OKAD221_eksamen.xlsx): regneark med levende formler, én fane per oppgavetype.

Brukes av tools/excel.py (bygger boka) og tools/excel_check.py (regner ut formlene med LibreOffice og
sammenligner med fasit fra eksamenssettene).

Hver fane bygges tom og fylles deretter med et eksempel fra en eksamensoppgave (første tilfelle i CASES),
så tallene som står der når boka åpnes, kan kontrolleres mot fasiten. Formlene er holdt enkle og synlige,
slik at de kan leses, kopieres og tilpasses under eksamen: ingen makroer, navn, matriseformler eller lenker ut av boka.
"""
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as col

FONT = 'Arial'
F_BASE = Font(name=FONT, size=10)
F_BOLD = Font(name=FONT, size=10, bold=True)
F_TITLE = Font(name=FONT, size=16, bold=True)
F_SEC = Font(name=FONT, size=12, bold=True)
F_MUTED = Font(name=FONT, size=9, italic=True, color='555555')
F_LINK = Font(name=FONT, size=10, color='0563C1', underline='single')
F_IN = Font(name=FONT, size=10, color='1F3FBF')
F_WARN = Font(name=FONT, size=10, bold=True, color='C00000')
FILL_IN = PatternFill('solid', fgColor='DDEBF7')    # inndata: skriv tallene fra oppgaven her
FILL_OPT = PatternFill('solid', fgColor='E2EFDA')   # forslag: formel som kan overskrives med et tall
FILL_ANS = PatternFill('solid', fgColor='FFF2A8')   # svar
FILL_HEAD = PatternFill('solid', fgColor='E7E6E6')
THIN = Side(style='thin', color='999999')
HAIR = Side(style='hair', color='BBBBBB')
KR = '#,##0;-#,##0;0'
KR2 = '#,##0.00;-#,##0.00;0.00'
PCT = '0.00%'
PCT4 = '0.0000%'
N2 = '0.00'
N4 = '0.0000'
N6 = '0.000000'
TAB_MAL = '548235'


class Mal:
    """Én malfane. Celler skrives med adresse, og navngitte celler (name=) brukes av eksemplene og kontrollen."""

    def __init__(self, wb, name, title, intro, widths, last='N', links=()):
        ws = wb.create_sheet(name)
        self.ws, self.a, self.last, self.name, self.title = ws, {}, last, name, title
        ws.sheet_view.showGridLines = False
        ws.sheet_properties.tabColor = TAB_MAL
        ws.page_setup.orientation = 'landscape'
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.column_dimensions['A'].width = 2
        for k, v in widths.items():
            ws.column_dimensions[k].width = v
        self.put('B1', title, 't').font = F_TITLE
        ws.row_dimensions[1].height = 26
        c = self.put('B2', '← Start', 't')
        c.hyperlink, c.font = "#'Start'!A1", F_LINK
        k = 3
        for txt, target in links:
            c = self.put(col(k) + '2', txt, 't')
            c.hyperlink, c.font = f"#'{target}'!A1", F_LINK
            need, k = len(txt) * 1.05 + 3, k + 1   # neste lenke begynner der denne teksten slutter
            while need > (ws.column_dimensions[col(k - 1)].width or 13):
                need, k = need - (ws.column_dimensions[col(k - 1)].width or 13), k + 1
        self.put('B3', 'Fargekoder:', 'm')
        for ref, end, txt, kind in [('C3', 'D3', 'Inndata', 'in'), ('E3', 'H3', 'Forslag (formel) – kan overskrives', 'opt'), ('I3', 'J3', 'Svar', 'ans')]:
            self.put(ref, txt, kind).alignment = Alignment(horizontal='left')
            ws.merge_cells(f'{ref}:{end}')
        self.note(4, intro)
        self.put('B5', None, 'b', name='eksempel')
        ws.merge_cells(f'B5:{last}5')
        ws['B5'].alignment = Alignment(wrap_text=True, vertical='top')

    def put(self, ref, v=None, kind='t', fmt=None, name=None):
        c = self.ws[ref]
        c.value = v
        c.font = {'in': F_IN, 'ans': F_BOLD, 'b': F_BOLD, 'h': F_BOLD, 'm': F_MUTED, 'sec': F_SEC}.get(kind, F_BASE)
        if kind in ('in', 'opt', 'ans', 'h'):
            c.fill = {'in': FILL_IN, 'opt': FILL_OPT, 'ans': FILL_ANS, 'h': FILL_HEAD}[kind]
        if kind in ('in', 'opt'):
            c.border = Border(bottom=HAIR, top=HAIR, left=HAIR, right=HAIR)
        if kind == 'h':
            c.border = Border(top=THIN, bottom=THIN)
            c.alignment = Alignment(horizontal='right' if c.column > 2 else 'left', vertical='top', wrap_text=True)
        if kind in ('t', 'b', 'm') and isinstance(v, str) and not v.startswith('='):
            c.alignment = Alignment(vertical='top', wrap_text=(kind == 'm' and False))
        if kind in ('t', 'b', 'm', 'sec') and isinstance(v, str) and v.startswith('='):
            c.data_type = 's'  # forklaring som begynner med likhetstegn, ikke en formel
        if fmt:
            c.number_format = fmt
        if name:
            self.a[name] = ref
        return c

    def warn(self, ref, formula, name=None):
        """Rød advarsel. Formelen gir tom tekst så lenge arket kan regne riktig."""
        c = self.put(ref, formula, 'c', name=name)
        c.font = F_WARN
        return c

    def sec(self, r, text):
        self.put(f'B{r}', text, 'sec')
        for k in range(2, self.ws[self.last + '1'].column + 1):
            self.ws.cell(r, k).border = Border(bottom=THIN)
        self.ws.row_dimensions[r].height = 20

    def note(self, r, text, first='B'):
        """Forklaring i liten skrift over hele bredden."""
        c = self.put(f'{first}{r}', text, 'm')
        c.alignment = Alignment(wrap_text=True, vertical='top')
        self.ws.merge_cells(f'{first}{r}:{self.last}{r}')
        width = sum((self.ws.column_dimensions[col(k)].width or 13) for k in range(self.ws[first + '1'].column, self.ws[self.last + '1'].column + 1))
        n = sum(max(1, -(-len(p) * 0.92 // width)) for p in text.split('\n'))
        self.ws.row_dimensions[r].height = max(13, int(n) * 12.5)

    def head(self, r, cells):
        """Tabellhode: {kolonne: tekst}."""
        for k, v in cells.items():
            self.put(f'{k}{r}', v, 'h')

    def years(self, r, label, y0, n=10, start=0):
        """Rad med årstall. y0 = kolonnenummeret til år 0."""
        self.put(f'B{r}', label, 'h')
        for t in range(start, n + 1):
            self.put(f'{col(y0 + t)}{r}', t, 'h')


def apply(ws, anchors, inputs):
    """Skriver inndata i en fane. Verdien er ett tall, en liste (bortover) eller ('v', liste) (nedover). ... hopper over en celle."""
    for k, v in inputs.items():
        c0 = ws[anchors[k]]
        seq, dr, dc = (v[1], 1, 0) if isinstance(v, tuple) else (v, 0, 1) if isinstance(v, list) else ([v], 0, 0)
        for i, x in enumerate(seq):
            if x is not ...:
                ws.cell(c0.row + dr * i, c0.column + dc * i).value = x


# ---------- 1. WACC og nåverdi etter skatt (kapittel 8 og 11) ----------
def mal_skatt(wb):
    m = Mal(wb, 'Mal WACC og skatt', 'Mal: WACC og nåverdi etter skatt (kapittel 8 og 11)',
            'Den store oppgaven til slutt i settet. Fyll inn de blå cellene fra oppgaveteksten. Kostnader i de blå radene skrives som positive tall, '
            'mens «Andre poster» skrives med fortegn (utbetaling med minus). Ta bare med relevante poster: ikke sunk cost, ikke fordelte felleskostnader som påløper uansett, '
            'og ikke avskrivninger. Grønne celler har et forslag som kan overskrives, for eksempel når mengden er oppgitt år for år. Arket regner inntil 10 år.',
            {'B': 44, 'C': 11, **{col(k): 13.5 for k in range(4, 15)}}, links=[('Løste eksamensoppgaver: Kap 8', 'Kap 8'), ('Formler', 'Formler')])
    Y0 = 4
    y = lambda t: col(Y0 + t)
    P = m.put

    m.sec(6, 'A. Avkastningskrav: KVM og WACC')
    rows = [('Risikofri rente', 'rf', PCT), ('Forventet markedsavkastning', 'rm', PCT), ('Aksjebeta', 'beta', N2),
            ('Lånerente før skatt', 'rg', PCT), ('Gjeldsandel G / (E + G)', 'gandel', PCT), ('Skattesats', 's', PCT)]
    for i, (lab, nm, fmt) in enumerate(rows):
        P(f'B{7 + i}', lab)
        P(f'C{7 + i}', None, 'in', fmt, nm)
    P('E7', 'Er markedets risikopremie oppgitt, er markedsavkastningen = risikofri rente + premien.', 'm')
    P('E11', 'Er gjeldsgraden G/E oppgitt: gjeldsandel = (G/E) / (1 + G/E).', 'm')
    P('B13', 'Egenkapitalandel')
    P('C13', '=1-C11', 'c', PCT)
    P('B14', 'Krav til egenkapitalen (KVM)')
    P('C14', '=C7+C9*(C8-C7)', 'ans', PCT, 're')
    P('E14', 'rf + beta · (rm − rf)', 'm')
    P('B15', 'WACC')
    P('C15', '=C14*C13+C10*(1-C12)*C11', 'ans', PCT4, 'wacc')
    P('E15', 're · E/(E+G) + rg · (1 − s) · G/(E+G)', 'm')
    P('B16', 'Avkastningskrav brukt i kalkylen')
    P('C16', '=C15', 'opt', PCT4, 'krav')
    P('E16', 'Skriv over hvis oppgaven oppgir kravet direkte.', 'm')

    m.sec(18, 'B. Investeringen')
    rows = [('Investering i anleggsmidler (det som aktiveres)', 'inv', KR), ('Saldosats', 'a', PCT), ('Levetid (år, høyst 10)', 'n', '0'),
            ('Salgsverdi ved levetidens slutt', 'sv', KR), ('Arbeidskapital i % av neste års omsetning', 'akpct', PCT)]
    for i, (lab, nm, fmt) in enumerate(rows):
        P(f'B{19 + i}', lab)
        P(f'C{19 + i}', None, 'in', fmt, nm)
    P('E19', 'Installasjon og montering som aktiveres, tas med her.', 'm')
    m.warn('E21', '=IF(C21>10,"Levetiden er over 10 år. Arket regner bare 10 år, så svarene i del D blir feil.","")', 'varsel_n')
    P('E22', 'Salgssummen skrives ned på saldoen («skattemessig gunstigste måte»).', 'm')
    P('E23', 'La stå tom når arbeidskapitalen er oppgitt i kroner, og skriv nivået i rad 31.', 'm')

    m.sec(25, 'C. Budsjett per år')
    m.years(26, 'År', Y0)
    P('C26', 'Årlig vekst', 'h')
    RY, RN = 26, '$C$21'
    for i, (lab, nm) in enumerate([('Mengde (enheter)', 'mengde'), ('Pris per enhet', 'pris'), ('Variabel enhetskostnad', 'vek'), ('Betalbare faste kostnader', 'fast')]):
        r = 27 + i
        P(f'B{r}', lab)
        P(f'C{r}', None, 'in', PCT, nm + '_vekst')
        P(f'{y(1)}{r}', None, 'in', KR if nm in ('mengde', 'fast') else KR2, nm)
        for t in range(2, 11):
            P(f'{y(t)}{r}', f'=IF({y(t)}${RY}>{RN},0,{y(t - 1)}{r}*(1+$C{r}))', 'opt', KR if nm in ('mengde', 'fast') else KR2)
    P('B31', 'Arbeidskapital, nivå ved slutten av året')
    for t in range(0, 11):
        f = f'=IF({y(t)}${RY}>={RN},0,$C$23*{y(t + 1)}33)' if t < 10 else '=0'
        P(f'{y(t)}31', f, 'opt', KR, 'aknivaa' if t == 0 else None)

    m.years(32, 'Kontantstrøm', Y0)
    P('B33', 'Omsetning')
    P('B34', 'Variable kostnader')
    P('B35', 'Betalbare faste kostnader')
    for k in range(4):
        P(f'B{36 + k}', None, 'in', None, f'andre{k + 1}_navn')
        for t in range(0, 11):
            P(f'{y(t)}{36 + k}', None, 'in', KR, f'andre{k + 1}' if t == 1 else None)
    P('C36', '← navn', 'm')
    P('B40', '= Kontantstrøm fra drift før skatt', 'b')
    P('B41', 'Skatt')
    P('B42', 'Anleggsmidler (kjøp og salg)')
    P('B43', 'Nåverdi av spart skatt, saldoavskrivning')
    P('B44', 'Nåverdi av økt skatt når salgssum skrives ned')
    P('B45', 'Endring i arbeidskapital')
    P('B46', None, 'in', None, 'etter_navn')
    P('C46', '← uten skatteeffekt', 'm')
    P('B47', '= Kontantstrøm etter skatt', 'b')
    for t in range(0, 11):
        c = y(t)
        if t:
            P(f'{c}33', f'={c}28*{c}27', 'c', KR)
            P(f'{c}34', f'=-{c}29*{c}27', 'c', KR)
            P(f'{c}35', f'=-{c}30', 'c', KR)
        P(f'{c}40', f'=SUM({c}33:{c}39)', 'c', KR).font = F_BOLD
        P(f'{c}41', f'=-$C$12*{c}40', 'c', KR)
        P(f'{c}42', '=-C19' if t == 0 else f'=IF({c}${RY}={RN},$C$22,0)', 'c', KR)
        if t == 0:
            P(f'{c}43', '=IFERROR(C19*C20*C12/(C16+C20),0)', 'c', KR, 'nvspart')
            P(f'{c}44', '=IFERROR(-C22*C20*C12/((C16+C20)*(1+C16)^C21),0)', 'c', KR)
        P(f'{c}45', f'=-{c}31' if t == 0 else f'=IF({c}${RY}>{RN},0,-({c}31-{y(t - 1)}31))', 'c', KR)
        P(f'{c}46', None, 'in', KR, 'etter' if t == 0 else None)
        cc = P(f'{c}47', f'={c}40+SUM({c}41:{c}46)', 'c', KR, 'cf0' if t == 0 else None)
        cc.font, cc.border = F_BOLD, Border(top=THIN, bottom=Side(style='double', color='000000'))
    P('E48', 'Skatten regnes av kontantstrømmen fra drift. Avskrivningene kommer inn gjennom nåverdien av spart skatt i år 0.', 'm')

    m.sec(50, 'D. Svar')
    P('B51', 'Nåverdi etter skatt')
    P('C51', f'={y(0)}47+NPV(C16,{y(1)}47:{y(10)}47)', 'ans', KR, 'nnv')
    P('E51', '= kontantstrøm år 0 + NNV(krav; år 1 til 10)', 'm')
    P('B52', 'Internrente etter skatt')
    P('C52', f'=IFERROR(IRR({y(0)}47:{y(10)}47),"")', 'ans', PCT, 'ir')
    P('E52', '= IR(år 0 til 10). Sammenlignes med kravet.', 'm')
    P('B53', 'Konklusjon')
    P('C53', '=IF(C51>0,"Lønnsomt: nåverdien er positiv",IF(C51<0,"Ulønnsomt: nåverdien er negativ",""))', 'c')
    m.warn('B54', '=E21', 'varsel_svar')
    P('B55', 'Hva salgsverdien betyr for nåverdien', 'b')
    P('B56', 'Nåverdi av salgssummen')
    P('C56', '=C22/(1+C16)^C21', 'c', KR)
    P('B57', 'Nåverdi av økt skatt (tapte avskrivninger)')
    P('C57', f'=-{y(0)}44', 'c', KR)
    P('B58', 'Endring i nåverdi på grunn av salgsverdien')
    P('C58', '=C56-C57', 'ans', KR, 'sv_effekt')
    P('B59', 'Nåverdi etter skatt uten salgsverdi')
    P('C59', '=C51-C58', 'c', KR, 'nnv_uten_sv')

    m.sec(61, 'E. Saldoavskrivning år for år (bare hvis oppgaven ber om tabellen)')
    m.years(62, 'År', Y0, start=1)
    for i, lab in enumerate(['Saldo ved årets start', 'Avskrivning', 'Spart skatt', 'Saldo ved årets slutt']):
        P(f'B{63 + i}', lab)
    for t in range(1, 11):
        c = y(t)
        P(f'{c}63', '=C19' if t == 1 else f'={y(t - 1)}66', 'c', KR)
        P(f'{c}64', f'=IF({c}$62>{RN},0,$C$20*{c}63)', 'c', KR)
        P(f'{c}65', f'=$C$12*{c}64', 'c', KR)
        P(f'{c}66', f'={c}63-{c}64', 'c', KR)
    m.note(67, 'Formelen i rad 43, investering · saldosats · skattesats / (krav + saldosats), forutsetter at saldoen avskrives videre også etter at prosjektet er slutt. '
               'Det er metoden løsningsforslagene bruker. Selges anleggsmidlet, trekkes nåverdien av de tapte avskrivningene fra i rad 44.')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 2. Prosjekt før skatt, to prosjekter og kritiske verdier (kapittel 2, 4, 5 og 6) ----------
def _payback(m, r_cf, r_acc, r_help, y, label_acc='Akkumulert kontantstrøm'):
    """Akkumulert kontantstrøm og hjelperad for tilbakebetalingstid med lineær fordeling i det siste året."""
    P = m.put
    P(f'B{r_acc}', label_acc)
    P(f'B{r_help}', 'Tilbakebetalt i løpet av året (hjelperad)', 'm')
    for t in range(0, 11):
        c = y(t)
        P(f'{c}{r_acc}', f'={c}{r_cf}' if t == 0 else f'={y(t - 1)}{r_acc}+{c}{r_cf}', 'c', KR)
        if t:
            P(f'{c}{r_help}', f'=IF(AND({y(t - 1)}{r_acc}<0,{c}{r_acc}>=0),{t - 1}-{y(t - 1)}{r_acc}/{c}{r_cf},"")', 'c', N2).font = F_MUTED
    return f'=IF(COUNT({y(1)}{r_help}:{y(10)}{r_help})=0,"Ikke tilbakebetalt",MIN({y(1)}{r_help}:{y(10)}{r_help}))'


def mal_prosjekt(wb):
    m = Mal(wb, 'Mal Prosjekt', 'Mal: prosjekt før skatt, to prosjekter og kritiske verdier (kapittel 2, 4, 5 og 6)',
            'Første oppgave i settet. Del A setter opp kontantstrømmen fra pris, mengde og kostnader og gir nåverdi, internrente og tilbakebetalingstid. '
            'Del B viser hvor mye prosjektet tåler. Del C sammenligner inntil tre prosjekter og finner avkastningskravet som gir lik nåverdi. '
            'Er kontantstrømmene oppgitt ferdige, kan du gå rett til del C. Kostnader i de blå radene skrives som positive tall, «Andre poster» med fortegn.',
            {'B': 44, **{col(k): 13.5 for k in range(3, 14)}}, last='M', links=[('Løste eksamensoppgaver: Kap 4', 'Kap 4'), ('Formler', 'Formler')])
    Y0 = 3
    y = lambda t: col(Y0 + t)
    P = m.put

    m.sec(6, 'A. Kalkyle for ett prosjekt')
    rows = [('Avkastningskrav', 'krav', PCT), ('Levetid (år, høyst 10)', 'n', '0'), ('Investering i anleggsmidler', 'inv', KR),
            ('Salgsverdi ved levetidens slutt', 'sv', KR), ('Arbeidskapital i % av neste års omsetning', 'akpct', PCT)]
    for i, (lab, nm, fmt) in enumerate(rows):
        P(f'B{7 + i}', lab)
        P(f'C{7 + i}', None, 'in', fmt, nm)
    P('E11', 'La stå tom når arbeidskapitalen er oppgitt i kroner, og skriv nivået i rad 18.', 'm')
    m.warn('E8', '=IF(C8>10,"Levetiden er over 10 år. Arket regner bare 10 år, så svarene i del A og B blir feil.","")', 'varsel_n')
    m.years(13, 'År', Y0)
    RY, RN = 13, '$C$8'
    for i, (lab, nm) in enumerate([('Mengde (enheter)', 'mengde'), ('Pris per enhet', 'pris'), ('Variabel enhetskostnad', 'vek'), ('Betalbare faste kostnader', 'fast')]):
        r = 14 + i
        P(f'B{r}', lab)
        P(f'{y(1)}{r}', None, 'in', KR if nm in ('mengde', 'fast') else KR2, nm)
        for t in range(2, 11):
            P(f'{y(t)}{r}', f'=IF({y(t)}${RY}>{RN},0,{y(t - 1)}{r})', 'opt', KR if nm in ('mengde', 'fast') else KR2)
    P('B18', 'Arbeidskapital, nivå ved slutten av året')
    for t in range(0, 11):
        P(f'{y(t)}18', f'=IF({y(t)}${RY}>={RN},0,$C$11*{y(t + 1)}20)' if t < 10 else '=0', 'opt', KR, 'aknivaa' if t == 0 else None)
    m.years(19, 'Kontantstrøm', Y0)
    P('B20', 'Omsetning')
    P('B21', 'Variable kostnader')
    P('B22', 'Betalbare faste kostnader')
    for k in range(3):
        P(f'B{23 + k}', None, 'in', None, f'andre{k + 1}_navn')
        for t in range(0, 11):
            P(f'{y(t)}{23 + k}', None, 'in', KR, f'andre{k + 1}' if t == 1 else None)
    P('B26', 'Anleggsmidler (kjøp og salg)')
    P('B27', 'Endring i arbeidskapital')
    P('B28', '= Kontantstrøm', 'b')
    for t in range(0, 11):
        c = y(t)
        if t:
            P(f'{c}20', f'={c}15*{c}14', 'c', KR)
            P(f'{c}21', f'=-{c}16*{c}14', 'c', KR)
            P(f'{c}22', f'=-{c}17', 'c', KR)
        P(f'{c}26', '=-C9' if t == 0 else f'=IF({c}${RY}={RN},$C$10,0)', 'c', KR)
        P(f'{c}27', f'=-{c}18' if t == 0 else f'=IF({c}${RY}>{RN},0,-({c}18-{y(t - 1)}18))', 'c', KR)
        cc = P(f'{c}28', f'=SUM({c}20:{c}27)', 'c', KR, 'cf0' if t == 0 else None)
        cc.font, cc.border = F_BOLD, Border(top=THIN, bottom=Side(style='double', color='000000'))
    pb = _payback(m, 28, 29, 30, y)
    P('B32', 'Nåverdi')
    P('C32', f'={y(0)}28+NPV(C7,{y(1)}28:{y(10)}28)', 'ans', KR, 'nnv')
    P('E32', '= kontantstrøm år 0 + NNV(krav; år 1 til 10)', 'm')
    P('B33', 'Internrente')
    P('C33', f'=IFERROR(IRR({y(0)}28:{y(10)}28),"")', 'ans', PCT, 'ir')
    P('E33', '= IR(år 0 til 10). Lønnsomt når internrenten er høyere enn kravet.', 'm')
    P('B34', 'Tilbakebetalingstid (år)')
    P('C34', pb, 'ans', N2, 'payback')
    P('E34', 'Uten rente. Kontantstrømmen antas jevnt fordelt i året den går i pluss.', 'm')
    P('B35', 'Nåverdiannuitet (nåverdien som like årlige beløp)')
    P('C35', '=IFERROR(-PMT(C7,C8,C32),"")', 'ans', KR, 'annuitet')
    P('E35', '= −AVDRAG(krav; levetid; nåverdi)', 'm')

    m.warn('B36', '=E8', 'varsel_svar')
    m.sec(37, 'B. Hvor mye tåler prosjektet? (kritiske verdier)')
    P('B38', 'Høyeste investering som gir nåverdi 0')
    P('C38', '=C9+C32', 'ans', KR, 'maks_inv')
    P('E38', '= investering + nåverdi', 'm')
    P('B39', 'Laveste salgsverdi som gir nåverdi 0')
    P('C39', '=C10-C32*(1+C7)^C8', 'ans', KR, 'min_sv')
    P('E39', '= salgsverdi − nåverdi · (1 + krav)^levetid', 'm')
    P('B40', 'Høyeste årlige faste kostnad som gir nåverdi 0')
    P('C40', f'=IFERROR({y(1)}17+C35,"")', 'ans', KR, 'maks_fast')
    P('E40', '= faste kostnader + nåverdiannuitet. Gjelder når kostnaden er lik hvert år.', 'm')
    m.note(41, 'Kritisk pris, mengde eller variabel enhetskostnad: bruk Målsøking (Data → Hva-skjer-hvis-analyse → Målsøking). Sett celle: C32. Til verdi: 0. '
               'Ved å endre celle: tallet i år 1 for raden du vil teste (D14, D15 eller D16), når de andre årene følger år 1. Løsningsforslagene godtar målsøking. '
               'Angre med Ctrl+Z etterpå, så inndataene er tilbake.')

    m.sec(43, 'C. Sammenligning av prosjekter (gjensidig utelukkende)')
    m.years(44, 'År', Y0)
    for i, nm in enumerate('ABC'):
        P(f'B{45 + i}', f'Kontantstrøm prosjekt {nm}')
        for t in range(0, 11):
            if nm == 'A':
                P(f'{y(t)}45', f'={y(t)}28', 'opt', KR, 'cfA' if t == 0 else None)
            else:
                P(f'{y(t)}{45 + i}', None, 'in', KR, f'cf{nm}' if t == 0 else None)
    P('B48', 'Differanse B − A')
    for t in range(0, 11):
        P(f'{y(t)}48', f'={y(t)}46-{y(t)}45', 'c', KR)
    pbs = [_payback(m, 45 + i, 50 + 2 * i, 51 + 2 * i, y, f'Akkumulert {nm}') for i, nm in enumerate('ABC')]
    m.head(57, {'B': '', 'C': 'A', 'D': 'B', 'E': 'C'})
    P('B58', 'Avkastningskrav')
    P('B59', 'Levetid (år)')
    P('B60', 'Nåverdi')
    P('B61', 'Internrente')
    P('B62', 'Tilbakebetalingstid (år)')
    P('B63', 'Nåverdiannuitet / årskostnad')
    for i, nm in enumerate('ABC'):
        c, r = col(3 + i), 45 + i
        P(f'{c}58', '=C7' if i == 0 else '=C58', 'opt', PCT, 'kravC' if i == 0 else None)
        if i == 0:
            P('C59', '=C8', 'opt', '0', 'nA')
        else:
            P(f'{c}59', None, 'in', '0', f'n{nm}')
        P(f'{c}60', f'={y(0)}{r}+NPV({c}58,{y(1)}{r}:{y(10)}{r})', 'ans', KR, f'nnv{nm}')
        P(f'{c}61', f'=IFERROR(IRR({y(0)}{r}:{y(10)}{r}),"")', 'ans', PCT, f'ir{nm}')
        P(f'{c}62', pbs[i], 'ans', N2, f'payback{nm}')
        P(f'{c}63', f'=IFERROR(-PMT({c}58,{c}59,{c}60),"")', 'ans', KR, f'ann{nm}')
    m.warn('G59', '=IF(MAX(C59:E59)>10,"Levetid over 10 år. Arket har bare 10 år med kontantstrøm, så annuiteten blir feil.","")', 'varsel_nC')
    P('G60', 'Velg prosjektet med høyest nåverdi når levetiden er lik.', 'm')
    P('G61', 'Internrenten kan rangere feil når prosjektene har ulik størrelse eller tidsprofil.', 'm')
    P('G63', 'Ulik levetid og gjentakelse: velg høyest annuitet (lavest årskostnad).', 'm')
    P('B65', 'Avkastningskrav som gir lik nåverdi for A og B')
    P('C65', f'=IFERROR(IRR({y(0)}48:{y(10)}48),"")', 'ans', PCT, 'fisher')
    P('E65', '= IR(differansen B − A). Under dette kravet har det ene høyest nåverdi, over det har det andre.', 'm')
    P('B67', 'Nåverdiprofil', 'b')
    P('B68', 'Avkastningskrav')
    for i, nm in enumerate('ABC'):
        P(f'B{69 + i}', f'Nåverdi {nm}')
    for k in range(0, 11):
        c = y(k)
        P(f'{c}68', k * 0.03, 'opt', '0.0%')
        for i in range(3):
            r = 45 + i
            P(f'{c}{69 + i}', f'=${y(0)}{r}+NPV({c}$68,${y(1)}{r}:${y(10)}{r})', 'c', KR)
    m.note(72, 'Nåverdiprofilen viser nåverdien for ulike krav. Merk B68:M71 og sett inn et linjediagram hvis oppgaven ber om figur. '
               'Der kurvene krysser hverandre, ligger kravet i C65. Der en kurve krysser null, ligger prosjektets internrente.')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 3. Portefølje av aksjer (kapittel 10 og 11) ----------
def mal_portefolje(wb):
    m = Mal(wb, 'Mal Portefølje', 'Mal: aksjer og portefølje (kapittel 10 og 11)',
            'Skriv sannsynlighetene og enten kursene eller avkastningene for hvert utfall. Er kursene oppgitt, regner arket avkastningen som sluttkurs / startkurs − 1. '
            'Er avkastningene oppgitt, skriver du dem rett i de grønne cellene. Alle prosenter skrives som prosent (12 %) eller desimaltall (0,12). '
            'Del B tar korrelasjonen fra utfallene, eller fra oppgaveteksten når den er oppgitt.',
            {'B': 40, **{col(k): 13.5 for k in range(3, 16)}}, last='O', links=[('Løste eksamensoppgaver: Kap 10', 'Kap 10'), ('Formler', 'Formler')])
    P = m.put
    m.sec(6, 'A. Utfall og avkastning')
    m.head(7, {'B': 'Utfall', 'C': 'Sannsynlighet A', 'D': 'Sannsynlighet B', 'E': 'Startkurs A', 'F': 'Sluttkurs A', 'G': 'Startkurs B', 'H': 'Sluttkurs B',
               'I': 'Avkastning A', 'J': 'Avkastning B', 'K': 'p · r (A)', 'L': 'p · r (B)', 'M': 'p · (r − E)² (A)', 'N': 'p · (r − E)² (B)', 'O': 'p · (rA − EA) · (rB − EB)'})
    m.ws.row_dimensions[7].height = 40
    for i in range(8):
        r = 8 + i
        P(f'B{r}', f'Utfall {i + 1}', 'in', None, 'utfall' if i == 0 else None)
        P(f'C{r}', None, 'in', N4, 'pA' if i == 0 else None)
        P(f'D{r}', f'=C{r}', 'opt', N4, 'pB' if i == 0 else None)
        for k, nm in zip('EFGH', ['startA', 'sluttA', 'startB', 'sluttB']):
            P(f'{k}{r}', None, 'in', N2, nm if i == 0 else None)
        P(f'I{r}', f'=IF(OR(E{r}="",F{r}=""),0,F{r}/E{r}-1)', 'opt', PCT, 'rA' if i == 0 else None)
        P(f'J{r}', f'=IF(OR(G{r}="",H{r}=""),0,H{r}/G{r}-1)', 'opt', PCT, 'rB' if i == 0 else None)
        P(f'K{r}', f'=C{r}*I{r}', 'c', N6)
        P(f'L{r}', f'=D{r}*J{r}', 'c', N6)
        P(f'M{r}', f'=C{r}*(I{r}-$C$20)^2', 'c', N6)
        P(f'N{r}', f'=D{r}*(J{r}-$D$20)^2', 'c', N6)
        P(f'O{r}', f'=C{r}*(I{r}-$C$20)*(J{r}-$D$20)', 'c', N6)
    P('B16', 'Sum', 'b')
    for k in 'CDKLMNO':
        c = P(f'{k}16', f'=SUM({k}8:{k}15)', 'c', N4 if k in 'CD' else N6)
        c.font, c.border = F_BOLD, Border(top=THIN, bottom=Side(style='double', color='000000'))
    m.warn('E16', '=IF(C16+D16=0,"",IF(AND(ABS(C16-1)<0.000001,ABS(D16-1)<0.000001),"","Sannsynlighetene skal summere til 1"))', 'varsel_p')
    m.note(17, 'Er det oppgitt observasjoner uten sannsynlighet, får hver rad sannsynligheten 1 / antall. Kovariansen i kolonne O forutsetter felles utfall: '
               'samme rad gjelder begge aksjene samtidig. Har aksjene hver sin fordeling, kan kovariansen ikke regnes ut fra tabellen, og oppgaven oppgir den (ofte 0).')
    m.head(19, {'B': 'Nøkkeltall', 'C': 'Aksje A', 'D': 'Aksje B'})
    P('B20', 'Forventet avkastning')
    P('C20', '=K16', 'ans', PCT, 'eA')
    P('D20', '=L16', 'ans', PCT, 'eB')
    P('B21', 'Varians')
    P('C21', '=M16', 'c', N6, 'varA')
    P('D21', '=N16', 'c', N6, 'varB')
    P('B22', 'Standardavvik')
    P('C22', '=SQRT(C21)', 'ans', PCT, 'sA')
    P('D22', '=SQRT(D21)', 'ans', PCT, 'sB')
    P('B23', 'Kovarians mellom A og B')
    P('C23', '=O16', 'ans', N6, 'covAB')
    P('B24', 'Korrelasjon mellom A og B')
    P('C24', '=IFERROR(C23/(C22*D22),0)', 'ans', N4, 'corrAB')
    P('F20', 'Sum av sannsynlighet · avkastning', 'm')
    P('F22', 'Kvadratroten av variansen', 'm')
    P('F24', 'Kovarians / (standardavvik A · standardavvik B). Ligger mellom −1 og 1.', 'm')
    m.note(25, 'Én aksje alene: en aksje er entydig best (dominerer) bare når den har høyest forventet avkastning og lavest standardavvik, eller er lik på det ene og best på det andre.')

    m.sec(27, 'B. Portefølje av A og B')
    m.head(28, {'B': '', 'C': 'Aksje A', 'D': 'Aksje B'})
    P('B29', 'Forventet avkastning')
    P('C29', '=C20', 'opt', PCT, 'eA_brukt')
    P('D29', '=D20', 'opt', PCT, 'eB_brukt')
    P('B30', 'Standardavvik')
    P('C30', '=C22', 'opt', PCT, 'sA_brukt')
    P('D30', '=D22', 'opt', PCT, 'sB_brukt')
    P('F29', 'Hentes fra del A. Skriv over når oppgaven oppgir tallene direkte.', 'm')
    P('B31', 'Korrelasjon oppgitt i oppgaven (valgfri)')
    P('C31', None, 'in', N4, 'rho')
    P('F31', 'Skriv 0 når oppgaven sier at aksjene er ukorrelerte. Tom celle bruker kovariansen fra del A.', 'm')
    P('B32', 'Kovarians brukt')
    P('C32', '=IF(ISBLANK(C31),C23,C31*C30*D30)', 'c', N6, 'cov')
    P('B33', 'Andel')
    P('C33', None, 'in', PCT, 'wA')
    P('D33', '=1-C33', 'c', PCT)
    P('B34', 'Porteføljens forventede avkastning')
    P('C34', '=C33*C29+D33*D29', 'ans', PCT, 'ep')
    P('B35', 'Porteføljens varians')
    P('C35', '=C33^2*C30^2+D33^2*D30^2+2*C33*D33*C32', 'c', N6, 'varp')
    P('F35', 'wA² · σA² + wB² · σB² + 2 · wA · wB · Kov(A, B)', 'm')
    P('B36', 'Porteføljens standardavvik')
    P('C36', '=SQRT(C35)', 'ans', PCT, 'sp')
    P('F36', 'Lavere enn det veide snittet av standardavvikene når korrelasjonen er under 1: diversifikasjonsgevinst.', 'm')
    P('B38', 'Porteføljen med lavest risiko (minimum varians)', 'b')
    P('B39', 'Andel')
    P('C39', '=IFERROR((D30^2-C32)/(C30^2+D30^2-2*C32),"")', 'ans', PCT, 'wmin')
    P('D39', '=IFERROR(1-C39,"")', 'ans', PCT)
    P('F39', 'Andel A = (σB² − Kov) / (σA² + σB² − 2 · Kov)', 'm')
    P('B40', 'Forventet avkastning')
    P('C40', '=IFERROR(C39*C29+D39*D29,"")', 'ans', PCT, 'emin')
    P('F40', '=IF(ISNUMBER(C39),IF(OR(C39<0,C39>1),"Andel utenfor 0–100 % betyr shortsalg. Uten shortsalg: alt i aksjen med lavest standardavvik.",""),"")', 'c', None, 'minmerk').font = F_MUTED
    P('B41', 'Standardavvik')
    P('C41', '=IFERROR(SQRT(C39^2*C30^2+D39^2*D30^2+2*C39*D39*C32),"")', 'ans', PCT, 'smin')
    P('B43', 'Andel A', 'h')
    P('B44', 'Andel B')
    P('B45', 'Forventet avkastning')
    P('B46', 'Standardavvik')
    for k in range(11):
        c = col(3 + k)
        P(f'{c}43', k / 10, 'opt', '0%')
        P(f'{c}44', f'=1-{c}43', 'c', '0%')
        P(f'{c}45', f'={c}43*$C$29+{c}44*$D$29', 'c', PCT)
        P(f'{c}46', f'=SQRT({c}43^2*$C$30^2+{c}44^2*$D$30^2+2*{c}43*{c}44*$C$32)', 'c', PCT)

    m.sec(48, 'C. Aksje kombinert med risikofri plassering')
    P('B49', 'Risikofri rente')
    P('C49', None, 'in', PCT, 'rf')
    P('B50', 'Andel plassert risikofritt')
    P('C50', None, 'in', PCT, 'wrf')
    m.head(51, {'B': '', 'C': 'Med aksje A', 'D': 'Med aksje B', 'E': 'Med porteføljen'})
    P('B52', 'Forventet avkastning')
    P('B53', 'Standardavvik')
    for k, e, s, nm in [('C', 'C29', 'C30', 'A'), ('D', 'D29', 'D30', 'B'), ('E', 'C34', 'C36', 'P')]:
        P(f'{k}52', f'=$C$50*$C$49+(1-$C$50)*{e}', 'ans', PCT, 'rfE' + nm)
        P(f'{k}53', f'=(1-$C$50)*{s}', 'ans', PCT, 'rfS' + nm)
    P('F53', 'Den risikofrie delen har standardavvik 0, så risikoen er aksjeandelen · aksjens standardavvik.', 'm')

    m.sec(55, 'D. Tre aksjer')
    m.head(56, {'B': 'Utfall', 'C': 'Sannsynlighet', 'D': 'Avkastning C', 'E': 'p · r (C)', 'F': 'p · (r − E)² (C)', 'G': 'p · (rA − EA) · (rC − EC)', 'H': 'p · (rB − EB) · (rC − EC)'})
    m.ws.row_dimensions[56].height = 40
    for i in range(8):
        r, a = 57 + i, 8 + i
        P(f'B{r}', f'=IF(B{a}="","",B{a})', 'c')
        P(f'C{r}', f'=C{a}', 'c', N4)
        P(f'D{r}', None, 'in', PCT, 'rC' if i == 0 else None)
        P(f'E{r}', f'=C{r}*D{r}', 'c', N6)
        P(f'F{r}', f'=C{r}*(D{r}-$C$67)^2', 'c', N6)
        P(f'G{r}', f'=C{r}*(I{a}-$C$20)*(D{r}-$C$67)', 'c', N6)
        P(f'H{r}', f'=C{r}*(J{a}-$D$20)*(D{r}-$C$67)', 'c', N6)
    P('B65', 'Sum', 'b')
    for k in 'EFGH':
        P(f'{k}65', f'=SUM({k}57:{k}64)', 'c', N6).font = F_BOLD
    P('B67', 'Forventet avkastning aksje C')
    P('C67', '=E65', 'ans', PCT, 'eC')
    P('B68', 'Standardavvik aksje C')
    P('C68', '=SQRT(F65)', 'ans', PCT, 'sC')
    m.head(69, {'B': '', 'C': 'A og B', 'D': 'A og C', 'E': 'B og C'})
    P('B70', 'Kovarians')
    P('C70', '=C23', 'ans', N6)
    P('D70', '=G65', 'ans', N6, 'covAC')
    P('E70', '=H65', 'ans', N6, 'covBC')
    P('B71', 'Korrelasjon')
    P('C71', '=C24', 'ans', N4)
    P('D71', '=IFERROR(D70/(C22*C68),0)', 'ans', N4, 'corrAC')
    P('E71', '=IFERROR(E70/(D22*C68),0)', 'ans', N4, 'corrBC')
    m.head(73, {'B': 'Portefølje', 'C': 'Aksje A', 'D': 'Aksje B', 'E': 'Aksje C'})
    P('B74', 'Andel')
    P('C74', None, 'in', PCT, 'w3A')
    P('D74', None, 'in', PCT, 'w3B')
    P('E74', '=1-C74-D74', 'c', PCT)
    P('F74', 'Sett andelen til 0 for en aksje som ikke er med, for eksempel for A og C alene.', 'm')
    P('B75', 'Forventet avkastning')
    P('C75', '=C74*C20+D74*D20+E74*C67', 'ans', PCT, 'e3')
    P('B76', 'Standardavvik')
    P('C76', '=SQRT(C74^2*C21+D74^2*D21+E74^2*F65+2*(C74*D74*C70+C74*E74*D70+D74*E74*E70))', 'ans', PCT, 's3')

    m.sec(78, 'E. Beta og kapitalverdimodellen')
    P('B79', 'Standardavvik for markedsporteføljen')
    P('C79', None, 'in', PCT, 'sm')
    P('B80', 'Kovarians mellom aksjen og markedet')
    P('C80', None, 'in', N6, 'covim')
    P('B81', 'Beta')
    P('C81', '=IFERROR(C80/C79^2,0)', 'opt', N4, 'betaK')
    P('F81', 'Kovarians med markedet / markedets varians. Skriv over når beta er oppgitt.', 'm')
    P('B82', 'Kovarians ut fra beta')
    P('C82', '=C81*C79^2', 'ans', N6, 'cov_fra_beta')
    P('F82', 'Beta · markedets varians', 'm')
    P('B83', 'Risikofri rente')
    P('C83', None, 'in', PCT, 'rfK')
    P('B84', 'Forventet markedsavkastning')
    P('C84', None, 'in', PCT, 'rmK')
    P('B85', 'Avkastningskrav etter KVM')
    P('C85', '=C83+C81*(C84-C83)', 'ans', PCT, 'kravK')
    P('B86', 'Aksjens standardavvik')
    P('C86', '=C22', 'opt', PCT, 'siK')
    P('B87', 'Systematisk risiko (beta · markedets standardavvik)')
    P('C87', '=C81*C79', 'c', PCT)
    P('B88', 'Usystematisk risiko')
    P('C88', '=SQRT(MAX(0,C86^2-C87^2))', 'c', PCT)
    m.note(89, 'Bare systematisk risiko gir høyere avkastningskrav. Er to aksjer riktig priset etter KVM og har lik forventet avkastning, har de lik beta. '
               'En forskjell i standardavvik mellom dem er da usystematisk risiko, som kan diversifiseres bort.')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 4. Obligasjoner, spotrenter og terminrenter (kapittel 4) ----------
def mal_obligasjon(wb):
    m = Mal(wb, 'Mal Obligasjon', 'Mal: obligasjoner, spotrenter og terminrenter (kapittel 4)',
            'Del A lager rentekurven. Er kurser på nullkupongobligasjoner oppgitt, regnes spotrentene ut. Er spotrentene oppgitt, skriver du dem i de grønne cellene i rad 12. '
            'Er det én markedsrente for alle år, holder det å fylle ut C7. Del B priser inntil tre obligasjoner med årlig kupong og gir durasjon, avkastning til forfall og ny kurs når renten endres.',
            {'B': 44, **{col(k): 13.5 for k in range(3, 14)}}, last='M', links=[('Løste eksamensoppgaver: Kap 4', 'Kap 4'), ('Formler', 'Formler')])
    Y0 = 3
    y = lambda t: col(Y0 + t)
    P = m.put
    m.sec(6, 'A. Rentekurve: spotrenter og terminrenter')
    P('B7', 'Markedsrente når den er lik for alle år')
    P('C7', None, 'in', PCT, 'flat')
    m.years(8, 'Løpetid (år)', Y0, start=1)
    P('B9', 'Kurs på nullkupongobligasjon')
    P('B10', 'Pålydende')
    P('B11', 'Spotrente fra nullkupongobligasjonen')
    P('B12', 'Spotrente brukt i arket')
    P('B13', 'Terminrente for ett år, fra året før')
    for t in range(1, 11):
        c = y(t)
        P(f'{c}9', None, 'in', N2, 'zkurs' if t == 1 else None)
        P(f'{c}10', 100, 'opt', N2)
        P(f'{c}11', f'=IF({c}9="","",({c}10/{c}9)^(1/{c}$8)-1)', 'c', PCT, 'zspot' if t == 1 else None)
        P(f'{c}12', f'=IF(ISNUMBER({c}11),{c}11,$C$7)', 'opt', PCT, 'spot' if t == 1 else None)
        if t > 1:
            P(f'{c}13', f'=IF(OR({c}12=0,{y(t - 1)}12=0),"",(1+{c}12)^{c}$8/(1+{y(t - 1)}12)^{y(t - 1)}$8-1)', 'c', PCT, 'f1' if t == 2 else None)
    m.note(14, 'Spotrente = (pålydende / kurs)^(1 / år) − 1. Terminrenten i kolonnen for år t gjelder fra år t − 1 til år t: (1 + spot t)^t / (1 + spot t−1)^(t−1) − 1.')
    P('B16', 'Terminrente mellom to valgfrie år', 'b')
    P('B17', 'Fra år')
    P('C17', None, 'in', '0', 'fa')
    P('B18', 'Til år')
    P('C18', None, 'in', '0', 'fb')
    P('B19', 'Terminrente per år')
    P('C19', f'=IFERROR(((1+INDEX($D$12:$M$12,C18))^C18/IF(C17=0,1,(1+INDEX($D$12:$M$12,C17))^C17))^(1/(C18-C17))-1,"")', 'ans', PCT, 'fab')
    P('E19', '((1 + spot til)^til / (1 + spot fra)^fra)^(1 / (til − fra)) − 1', 'm')

    m.sec(21, 'B. Obligasjoner med årlig kupong')
    m.head(22, {'B': '', 'C': 'Obligasjon A', 'D': 'Obligasjon B', 'E': 'Obligasjon C'})
    for r, lab, nm, fmt in [(23, 'Pålydende', 'paal', N2), (24, 'Kupongrente', 'kup', PCT), (25, 'Løpetid (år, høyst 10)', 'lop', '0')]:
        P(f'B{r}', lab)
        for i, k in enumerate('CDE'):
            P(f'{k}{r}', None, 'in', fmt, nm if i == 0 else None)
    m.warn('G25', '=IF(MAX(C25:E25)>10,"Løpetiden er over 10 år. Arket regner bare 10 år, så kurs, durasjon og avkastning til forfall blir feil.","")', 'varsel_lop')
    m.years(27, 'År', Y0)
    for i, (k, nm) in enumerate(zip('CDE', 'ABC')):
        P(f'B{28 + i}', f'Kontantstrøm {nm}')
        P(f'B{31 + i}', f'Nåverdi {nm}')
        P(f'B{34 + i}', f'År · nåverdi {nm}')
        P(f'C{28 + i}', f'=-{k}41', 'c', N2)
        for t in range(1, 11):
            c = y(t)
            P(f'{c}{28 + i}', f'=IF({c}$27<${k}$25,${k}$23*${k}$24,IF({c}$27=${k}$25,${k}$23*(1+${k}$24),0))', 'c', N2)
            P(f'{c}{31 + i}', f'={c}{28 + i}/(1+{c}$12)^{c}$27', 'c', N4)
            P(f'{c}{34 + i}', f'={c}$27*{c}{31 + i}', 'c', N4)
    P('E37', 'År 0 i kontantstrømmen er kjøpet til markedskurs (rad 41) og brukes bare til avkastning til forfall.', 'm')
    m.head(38, {'B': '', 'C': 'Obligasjon A', 'D': 'Obligasjon B', 'E': 'Obligasjon C'})
    labs = [(39, 'Kurs (nåverdi av kupongene og pålydende)'), (40, 'Durasjon (Macaulay, år)'), (41, 'Kurs i markedet, for avkastning til forfall'),
            (42, 'Avkastning til forfall (YTM)'), (43, 'Modifisert durasjon'), (44, 'Ny markedsrente'), (45, 'Ny kurs'), (46, 'Kursendring'), (47, 'Kursendring i prosent')]
    for r, lab in labs:
        P(f'B{r}', lab)
    for i, (k, nm) in enumerate(zip('CDE', 'ABC')):
        cf, nv, tn = 28 + i, 31 + i, 34 + i
        P(f'{k}39', f'=SUM(D{nv}:M{nv})', 'ans', N2, 'kurs' + nm)
        P(f'{k}40', f'=IFERROR(SUM(D{tn}:M{tn})/{k}39,"")', 'ans', N2, 'dur' + nm)
        P(f'{k}41', f'={k}39', 'opt', N2, 'mkurs' + nm)
        P(f'{k}42', f'=IFERROR(IRR(C{cf}:M{cf}),"")', 'ans', PCT, 'ytm' + nm)
        P(f'{k}43', f'=IFERROR({k}40/(1+{k}42),"")', 'c', N2, 'mdur' + nm)
        P(f'{k}44', None, 'in', PCT, 'ny' + nm)
        P(f'{k}45', f'=IF(ISBLANK({k}44),"",NPV({k}44,D{cf}:M{cf}))', 'ans', N2, 'nykurs' + nm)
        P(f'{k}46', f'=IF(ISBLANK({k}44),"",{k}45-{k}39)', 'c', N2)
        P(f'{k}47', f'=IF(ISBLANK({k}44),"",{k}45/{k}39-1)', 'c', PCT)
    m.warn('G39', '=G25', 'varsel_svar')
    P('G40', 'Sum av (år · nåverdi) / kurs', 'm')
    P('G41', 'Skriv over når oppgaven oppgir hva obligasjonen omsettes for.', 'm')
    P('G42', 'Internrenten når du kjøper til markedskurs og får kupongene og pålydende', 'm')
    P('G43', 'Durasjon / (1 + avkastning til forfall)', 'm')
    P('G45', 'De samme kontantstrømmene diskontert med den nye renten', 'm')
    m.note(48, 'Kursen stiger når renten faller, og faller når renten stiger. Lengre durasjon gir større kursutslag. Kupongrente under markedsrenten gir kurs under pålydende. '
               'Halvårlige kuponger: regn i halvår, med halv kupongrente, halv rente og dobbelt så mange perioder. Durasjonen kommer da i halvår.')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 5. Lån, effektiv rente og kortsiktig finansiering (kapittel 7 og 9) ----------
def mal_laan(wb):
    m = Mal(wb, 'Mal Lån', 'Mal: lån, effektiv rente og kortsiktig kreditt (kapittel 7 og 9)',
            'Del A er annuitetslånet fra de fleste låneoppgavene: terminbeløp, renter og avdrag, effektiv rente, restgjeld og endringer underveis. '
            'Del B regner om mellom nominell og effektiv rente og gir realrente etter skatt. Del C er kassekreditt og del D leverandørkreditt. '
            'Del E er serielån og avdragsfritt lån, og del F finner effektiv rente for en hvilken som helst betalingsrekke, for eksempel rentefri kreditt med gebyrer.',
            {'B': 48, **{col(k): 13.5 for k in range(3, 15)}, 'H': 17, 'I': 17, 'J': 17}, links=[('Løste eksamensoppgaver: Kap 7', 'Kap 7'), ('Formler', 'Formler')])
    P = m.put
    m.sec(6, 'A. Annuitetslån')
    for i, (lab, nm, fmt) in enumerate([('Lånebeløp', 'L', KR), ('Nominell årsrente', 'r', PCT), ('Løpetid (år)', 'aar', '0'), ('Terminer per år', 'm', '0'),
                                        ('Etableringsgebyr', 'etab', KR), ('Termingebyr', 'tg', KR)]):
        P(f'B{7 + i}', lab)
        P(f'C{7 + i}', None, 'in', fmt, nm)
    P('E7', 'Er gebyret lagt til lånet, skriver du hele lånet her og gebyret i C11.', 'm')
    P('E10', 'Månedlig 12, kvartalsvis 4, halvårlig 2, årlig 1', 'm')
    rows = [(14, 'Terminrente', '=IFERROR(C8/C10,0)', 'c', PCT4, 'i', 'Nominell årsrente / terminer per år'),
            (15, 'Antall terminer', '=C9*C10', 'c', '0', 'N', None),
            (16, 'Terminbeløp (renter og avdrag)', '=IFERROR(-PMT(C14,C15,C7),0)', 'ans', KR2, 'pmt', '= −AVDRAG(terminrente; antall terminer; lån)'),
            (17, 'Betaling per termin med gebyr', '=C16+C12', 'c', KR2, 'bet', None),
            (18, 'Netto utbetalt', '=C7-C11', 'c', KR2, 'netto', 'Lånebeløp − etableringsgebyr'),
            (19, 'Effektiv terminrente', '=IFERROR(RATE(C15,-C17,C18),"")', 'c', PCT4, 'efft', '= RENTE(antall terminer; −betaling med gebyr; netto utbetalt)'),
            (20, 'Effektiv årsrente', '=IFERROR((1+C19)^C10-1,"")', 'ans', PCT, 'eff', '(1 + effektiv terminrente)^terminer per år − 1'),
            (21, 'Sum renter over hele løpetiden', '=C16*C15-C7', 'c', KR, 'sumrenter', None)]
    for r, lab, f, kind, fmt, nm, hint in rows:
        P(f'B{r}', lab)
        P(f'C{r}', f, kind, fmt, nm)
        if hint:
            P(f'E{r}', hint, 'm')
    P('B23', 'Termin', 'h')
    for i, lab in enumerate(['Restgjeld ved terminens start', 'Rente', 'Avdrag', 'Restgjeld ved terminens slutt']):
        P(f'B{24 + i}', lab)
    for k in range(6):
        c = col(3 + k)
        P(f'{c}23', k + 1, 'h')
        P(f'{c}24', '=C7' if k == 0 else f'={col(2 + k)}27', 'c', KR2)
        P(f'{c}25', f'={c}24*$C$14', 'c', KR2, 'rente1' if k == 0 else 'rente2' if k == 1 else None)
        P(f'{c}26', f'=$C$16-{c}25', 'c', KR2, 'avdrag1' if k == 0 else 'avdrag2' if k == 1 else None)
        P(f'{c}27', f'={c}24-{c}26', 'c', KR2)
    P('J25', 'Rente = restgjeld ved start · terminrente. Avdrag = terminbeløp − rente.', 'm')
    P('B29', 'Renter og avdrag i en valgfri termin', 'b')
    P('B30', 'Termin nummer')
    P('C30', None, 'in', '0', 'k')
    P('B31', 'Rente')
    P('C31', '=IF(ISBLANK(C30),"",-IPMT(C14,C30,C15,C7))', 'ans', KR2, 'rentek')
    P('E31', '= −RAVDRAG(terminrente; termin; antall terminer; lån)', 'm')
    P('B32', 'Avdrag')
    P('C32', '=IF(ISBLANK(C30),"",-PPMT(C14,C30,C15,C7))', 'ans', KR2, 'avdragk')
    P('E32', '= −AMORT(terminrente; termin; antall terminer; lån)', 'm')
    P('B34', 'Restgjeld og endringer underveis', 'b')
    P('B35', 'Gjenstående terminer')
    P('C35', None, 'in', '0', 'rest')
    P('E35', 'Gjenstår 2 år med månedlige terminer: 24. Hele lånet: samme tall som antall terminer.', 'm')
    P('B36', 'Restgjeld')
    P('C36', '=PV(C14,C35,-C16)', 'ans', KR2, 'restgjeld')
    P('E36', '= NÅVERDI(terminrente; gjenstående terminer; −terminbeløp). Termingebyret er ikke med.', 'm')
    P('B37', 'Ny nominell årsrente (valgfri)')
    P('C37', None, 'in', PCT, 'nyr')
    P('B38', 'Nåverdi av gjenstående betalinger til ny rente')
    P('C38', '=IF(ISBLANK(C37),"",PV(C37/C10,C35,-C16))', 'c', KR2, 'nvny')
    P('B39', 'Overkurs (+) eller underkurs (−) på fastrentelån')
    P('C39', '=IF(ISBLANK(C37),"",C38-C36)', 'ans', KR2, 'kurs')
    P('E39', 'Overkurs når renten har falt: lånet er verdt mer enn restgjelden, og banken krever mellomlegget ved innfrielse.', 'm')
    P('B40', 'Nytt terminbeløp hvis renten endres til den nye')
    P('C40', '=IF(ISBLANK(C37),"",-PMT(C37/C10,C35,C36))', 'c', KR2, 'nypmt')
    P('B41', 'Selvvalgt terminbeløp uten gebyr (valgfri)')
    P('C41', None, 'in', KR2, 'egenpmt')
    P('B42', 'Antall terminer til restgjelden er nedbetalt')
    P('C42', '=IF(ISBLANK(C41),"",NPER(C14,-C41,C36))', 'ans', N2, 'nper')
    P('E42', '= PERIODER(terminrente; −beløp; restgjeld)', 'm')
    P('B43', 'Det samme i år')
    P('C43', '=IF(ISBLANK(C41),"",C42/C10)', 'c', N2, 'nperaar')

    m.sec(45, 'B. Nominell rente, effektiv rente og realrente etter skatt')
    rows = [(46, 'Nominell årsrente', None, 'in', PCT, 'nom', None), (47, 'Terminer per år', None, 'in', '0', 'nomm', None),
            (48, 'Effektiv årsrente', '=IF(ISBLANK(C46),"",(1+C46/C47)^C47-1)', 'ans', PCT, 'effnom', '(1 + nominell / terminer)^terminer − 1'),
            (49, 'Effektiv årsrente oppgitt (valgfri)', None, 'in', PCT, 'effin', None),
            (50, 'Nominell årsrente som gir den effektive renten', '=IF(ISBLANK(C49),"",C47*((1+C49)^(1/C47)-1))', 'ans', PCT, 'nomfraeff', 'terminer · ((1 + effektiv)^(1 / terminer) − 1)'),
            (52, 'Lånerente før skatt', '=C20', 'opt', PCT, 'rr', 'Forslaget er effektiv årsrente fra del A. Løsningsforslaget godtar også nominell rente.'),
            (53, 'Skattesats', None, 'in', PCT, 'rs', None), (54, 'Inflasjon', None, 'in', PCT, 'rj', None),
            (55, 'Rente etter skatt', '=IFERROR(C52*(1-C53),"")', 'c', PCT, 'retter', 'Rente · (1 − skattesats)'),
            (56, 'Realrente etter skatt', '=IFERROR((1+C55)/(1+C54)-1,"")', 'ans', PCT, 'real', '(1 + rente etter skatt) / (1 + inflasjon) − 1')]
    for r, lab, f, kind, fmt, nm, hint in rows:
        P(f'B{r}', lab)
        P(f'C{r}', f, kind, fmt, nm)
        if hint:
            P(f'E{r}', hint, 'm')

    m.sec(58, 'C. Kassekreditt')
    for i, (lab, nm, fmt) in enumerate([('Kredittramme (limit)', 'kl', KR), ('Rente per år på trukket beløp', 'kr', PCT), ('Provisjon per periode i % av rammen', 'kp', PCT),
                                        ('Perioder per år', 'km', '0'), ('Tilleggsrente per år på trekk over grensen (valgfri)', 'kt', PCT), ('Grense for tilleggsrente i % av rammen (valgfri)', 'kg', PCT)]):
        P(f'B{59 + i}', lab)
        P(f'C{59 + i}', None, 'in', fmt, nm)
    P('E62', 'Provisjon per kvartal: 4. Per måned: 12.', 'm')
    for i, lab in enumerate(['Utnyttelsesgrad', 'Trukket beløp', 'Rente i perioden', 'Provisjon i perioden', 'Sum betalt i perioden', 'Effektiv rente per periode', 'Effektiv årsrente']):
        P(f'B{66 + i}', lab)
    for j, c in enumerate('CDE'):
        P(f'{c}66', None, 'in', PCT, 'ku' if j == 0 else None)
        P(f'{c}67', f'=$C$59*{c}66', 'c', KR)
        g = '$C$59*IF(ISBLANK($C$64),1,$C$64)'
        P(f'{c}68', f'=IFERROR(($C$60*MIN({c}67,{g})+($C$60+$C$63)*MAX(0,{c}67-{g}))/$C$62,0)', 'c', KR)
        P(f'{c}69', '=$C$61*$C$59', 'c', KR)
        P(f'{c}70', f'={c}68+{c}69', 'c', KR)
        P(f'{c}71', f'=IF(ISBLANK({c}66),"",{c}70/{c}67)', 'c', PCT4)
        P(f'{c}72', f'=IF(ISBLANK({c}66),"",(1+{c}71)^$C$62-1)', 'ans', PCT, 'keff' + 'ABC'[j])
    P('G69', 'Provisjonen regnes av hele rammen, også den delen som ikke er brukt.', 'm')
    P('G72', 'Lav utnyttelse gir høy effektiv rente, fordi provisjonen fordeles på et lite lån.', 'm')

    m.sec(74, 'D. Leverandørkreditt og kontantrabatt')
    rows = [(75, 'Kontantrabatt', None, 'in', PCT, 'lr', None), (76, 'Rabatten gjelder ved betaling innen (dager)', None, 'in', '0', 'la', None),
            (77, 'Ellers forfaller hele beløpet etter (dager)', None, 'in', '0', 'lb', None),
            (78, 'Tillegg ved for sen betaling i % av beløpet (valgfri)', None, 'in', PCT, 'lt', 'Forsinkelsesrente 1,5 % per påbegynt måned i én måned: 1,5 %.'),
            (79, 'Betaling skjer etter (dager)', '=C77', 'opt', '0', 'lc', 'Skriv over når det betales etter forfall.'),
            (80, 'Dager i året', None, 'in', '0', 'ld', 'Bruk tallet oppgaven oppgir. Bokas løsninger bruker 360 i de fleste oppgavene.'),
            (81, 'Rente for kredittiden', '=(1+C78)/(1-C75)-1', 'c', PCT4, 'lp', 'Du betaler (1 + tillegg) senere i stedet for (1 − rabatt) nå.'),
            (82, 'Kredittid (dager)', '=C79-C76', 'c', '0', 'lk', None),
            (83, 'Effektiv årsrente', '=IFERROR((1+C81)^(C80/C82)-1,"")', 'ans', PCT, 'leff', 'Lån i banken lønner seg når lånerenten er lavere enn dette.')]
    for r, lab, f, kind, fmt, nm, hint in rows:
        P(f'B{r}', lab)
        P(f'C{r}', f, kind, fmt, nm)
        if hint:
            P(f'E{r}', hint, 'm')

    m.sec(85, 'E. Serielån og avdragsfritt lån')
    rows = [(86, 'Lånebeløp', '=C7', 'opt', KR, 'sL'), (87, 'Nominell årsrente', '=C8', 'opt', PCT, 'sr'), (88, 'Løpetid (år)', '=C9', 'opt', '0', 'saar'),
            (89, 'Terminer per år', '=C10', 'opt', '0', 'sm'), (90, 'Etableringsgebyr', '=C11', 'opt', KR, 'setab'), (91, 'Termingebyr', '=C12', 'opt', KR, 'stg'),
            (92, 'Avdragsfrie terminer i starten', None, 'in', '0', 'fri'), (93, 'Antall terminer (høyst 60)', '=C88*C89', 'c', '0', 'sN'),
            (94, 'Effektiv terminrente', '=IF(C93>60,"",IFERROR(IRR(F98:F158,0.01),""))', 'c', PCT4, 'sefft'), (95, 'Effektiv årsrente', '=IFERROR((1+C94)^C89-1,"")', 'ans', PCT, 'seff')]
    for r, lab, f, kind, fmt, nm in rows:
        P(f'B{r}', lab)
        P(f'C{r}', f, kind, fmt, nm)
    P('D86', '← forslagene er hentet fra del A', 'm')
    P('D92', 'Avdragsfritt lån: antall terminer − 1', 'm')
    m.warn('D93', '=IF(C93>60,"Del E regner høyst 60 terminer. Lånet her har flere, så effektiv rente vises ikke.","")', 'varsel_sN')
    m.head(97, {'B': 'Termin', 'C': 'Restgjeld ved start', 'D': 'Avdrag', 'E': 'Rente', 'F': 'Kontantstrøm'})
    m.ws.row_dimensions[97].height = 28
    P('B98', 0, 'c', '0').alignment = Alignment(horizontal='left')
    P('F98', '=C86-C90', 'c', KR2)
    for t in range(1, 61):
        r = 98 + t
        P(f'B{r}', t, 'c', '0').alignment = Alignment(horizontal='left')
        P(f'C{r}', '=$C$86' if t == 1 else f'=C{r - 1}-D{r - 1}', 'c', KR2)
        P(f'D{r}', f'=IF(AND(B{r}>$C$92,B{r}<=$C$93),$C$86/($C$93-$C$92),0)', 'c', KR2, 'savdrag1' if t == 1 else None)
        P(f'E{r}', f'=IF(B{r}<=$C$93,C{r}*$C$87/$C$89,0)', 'c', KR2, 'srente1' if t == 1 else None)
        P(f'F{r}', f'=IF(B{r}<=$C$93,-(D{r}+E{r}+$C$91),0)', 'c', KR2)

    P('H85', 'F. Effektiv rente av en betalingsrekke', 'sec')
    rows = [(86, 'Mottatt i dag (kontantpris eller netto lån)', None, 'in', KR2, 'cm'), (87, 'Fast betaling per termin, med gebyr', None, 'in', KR2, 'cb'),
            (88, 'Herav gebyr per termin', None, 'in', KR2, 'cg'), (89, 'Antall terminer (høyst 60)', None, 'in', '0', 'cn'), (90, 'Terminer per år', None, 'in', '0', 'cmm'),
            (91, 'Ekstra betaling i første termin', None, 'in', KR2, 'c1'), (92, 'Ekstra betaling i siste termin', None, 'in', KR2, 'cs'),
            (93, 'Effektiv terminrente', '=IF(K89>60,"",IFERROR(IRR(I98:I158,0.01),""))', 'c', PCT4, 'cefft'), (94, 'Effektiv årsrente', '=IFERROR((1+K93)^K90-1,"")', 'ans', PCT, 'ceff'),
            (95, 'Nominell årsrente (uten gebyrer)', '=IFERROR(K90*RATE(K89,-(K87-K88),K86),"")', 'ans', PCT, 'cnom')]
    for r, lab, f, kind, fmt, nm in rows:
        P(f'H{r}', lab)
        P(f'K{r}', f, kind, fmt, nm)
    P('L92', 'For eksempel kontantprisen ved rentefri kreditt.', 'm')
    m.warn('L89', '=IF(K89>60,"Del F regner høyst 60 terminer, så effektiv rente vises ikke.","")', 'varsel_cn')
    P('L95', 'Gjelder like terminbeløp uten ekstra betaling til slutt.', 'm')
    m.head(97, {'H': 'Termin', 'I': 'Kontantstrøm'})
    P('H98', 0, 'c', '0')
    P('I98', '=K86', 'opt', KR2, 'ccf0')
    for t in range(1, 61):
        r = 98 + t
        P(f'H{r}', t, 'c', '0')
        P(f'I{r}', f'=IF(H{r}>$K$89,0,-($K$87+IF(H{r}=1,$K$91,0)+IF(H{r}=$K$89,$K$92,0)))', 'opt', KR2)
    P('J98', 'Kontantstrømmen kan overskrives termin for termin når betalingene er ujevne.', 'm')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 6. Økonomisk levetid og utskifting (kapittel 4) ----------
def mal_levetid(wb):
    m = Mal(wb, 'Mal Levetid', 'Mal: økonomisk levetid og utskifting (kapittel 4)',
            'Skriv investeringen, kravet, kontantstrømmen fra drift for hvert år og hva eiendelen kan selges for i slutten av hvert år. '
            'Arket regner nåverdien og nåverdiannuiteten for hver mulig levetid. Kostnader skrives med minus. Sammenligning av maskiner med ulik levetid ligger i del C i «Mal Prosjekt».',
            {'B': 48, **{col(k): 13.5 for k in range(3, 14)}}, last='M', links=[('Løste eksamensoppgaver: Kap 4', 'Kap 4'), ('Formler', 'Formler')])
    y = lambda t: col(3 + t)
    P = m.put
    m.sec(6, 'A. Inndata')
    P('B7', 'Investering (kjøp og montering)')
    P('C7', None, 'in', KR, 'inv')
    P('B8', 'Avkastningskrav')
    P('C8', None, 'in', PCT, 'krav')
    m.years(9, 'År', 3, start=1)
    P('B10', 'Netto kontantstrøm fra drift')
    P('B11', 'Salgsverdi hvis eiendelen selges i slutten av året')
    m.sec(13, 'B. Nåverdi og annuitet for hver mulig levetid')
    m.years(14, 'Levetid (år)', 3, start=1)
    for i, lab in enumerate(['Nåverdi av årets kontantstrøm fra drift', 'Nåverdi av salgsverdien', 'Nåverdi ved denne levetiden', 'Nåverdiannuitet ved denne levetiden']):
        P(f'B{15 + i}', lab)
    for t in range(1, 11):
        c = y(t)
        P(f'{c}10', None, 'in', KR, 'cf' if t == 1 else None)
        P(f'{c}11', None, 'in', KR, 'sv' if t == 1 else None)
        P(f'{c}15', f'=IF({c}10="","",{c}10/(1+$C$8)^{c}$14)', 'c', KR)
        P(f'{c}16', f'=IF({c}10="","",{c}11/(1+$C$8)^{c}$14)', 'c', KR)
        P(f'{c}17', f'=IF({c}10="","",-$C$7+SUM($D15:{c}15)+{c}16)', 'ans', KR, f'nnv{t}')
        P(f'{c}18', f'=IF({c}10="","",-PMT($C$8,{c}$14,{c}17))', 'ans', KR, f'ann{t}')
    P('B20', 'Høyeste nåverdi')
    P('C20', '=MAX(D17:M17)', 'c', KR, 'maksnnv')
    P('B21', 'Optimal levetid for en engangsinvestering (år)')
    P('C21', '=IFERROR(INDEX(D14:M14,MATCH(C20,D17:M17,0)),"")', 'ans', '0', 'opt1')
    P('E21', 'Levetiden med høyest nåverdi', 'm')
    P('B22', 'Høyeste nåverdiannuitet')
    P('C22', '=MAX(D18:M18)', 'c', KR, 'maksann')
    P('B23', 'Optimal utskiftingstid ved gjentakelse i all fremtid (år)')
    P('C23', '=IFERROR(INDEX(D14:M14,MATCH(C22,D18:M18,0)),"")', 'ans', '0', 'opt2')
    P('E23', 'Levetiden med høyest nåverdiannuitet. Er alt kostnader, er det lavest årskostnad.', 'm')
    P('B24', 'Nåverdi av en evig kjede med optimal utskifting')
    P('C24', '=IFERROR(C22/C8,"")', 'c', KR, 'kjede')
    m.note(25, 'Nåverdien ved en levetid = − investering + nåverdien av driften til og med det året + nåverdien av salgsverdien det året. '
               'Nåverdiannuitet = −AVDRAG(krav; levetid; nåverdi). Investeringen er lønnsom når nåverdien er positiv ved optimal levetid.')
    m.sec(27, 'C. Lønner det seg å beholde eiendelen ett år til?')
    m.years(28, 'År', 3, start=1)
    P('B29', 'Gevinst ved å beholde eiendelen dette året')
    for t in range(1, 11):
        c = y(t)
        prev = '$C$7' if t == 1 else f'{y(t - 1)}11'
        P(f'{c}29', f'=IF({c}10="","",{c}10+{c}11-{prev}*(1+$C$8))', 'c', KR)
    m.note(30, 'Gevinsten er årets kontantstrøm + salgsverdien i slutten av året − salgsverdien i starten av året med ett års rente. '
               'For en engangsinvestering beholdes eiendelen så lenge gevinsten er positiv, når gevinsten faller jevnt.')
    m.ws.freeze_panes = 'C1'
    return m


# ---------- 7. Renteregning (kapittel 3) ----------
def mal_rente(wb):
    m = Mal(wb, 'Mal Rente', 'Mal: renteregning og annuiteter (kapittel 3)',
            'Korte regnestykker som ofte er deloppgaver: nåverdi og sluttverdi av ett beløp, like årlige beløp, evigvarende og voksende beløp, og en ujevn kontantstrøm gjort om til like årlige beløp. '
            'Beløp skrives som positive tall. Rente og antall perioder må gjelde samme periode: månedlige beløp krever månedsrente og antall måneder.',
            {'B': 48, **{col(k): 13.5 for k in range(3, 14)}}, last='M', links=[('Løste eksamensoppgaver: Kap 3', 'Kap 3'), ('Formler', 'Formler')])
    P = m.put

    def block(rows):
        for r, lab, f, kind, fmt, nm, hint in rows:
            P(f'B{r}', lab)
            P(f'C{r}', f, kind, fmt, nm)
            if hint:
                P(f'E{r}', hint, 'm')

    m.sec(6, 'A. Ett beløp')
    block([(7, 'Beløp i dag', None, 'in', KR2, 'a_pv', None), (8, 'Rente per år', None, 'in', PCT, 'a_r', None), (9, 'Antall år', None, 'in', N2, 'a_n', None),
           (10, 'Sluttverdi', '=C7*(1+C8)^C9', 'ans', KR2, 'a_fv', 'Beløp · (1 + rente)^år. Skifter renten underveis, ganges periodene sammen.'),
           (12, 'Beløp som kommer senere', None, 'in', KR2, 'b_fv', None), (13, 'Rente per år', None, 'in', PCT, 'b_r', None), (14, 'Antall år til beløpet kommer', None, 'in', N2, 'b_n', None),
           (15, 'Nåverdi', '=C12/(1+C13)^C14', 'ans', KR2, 'b_pv', 'Beløp / (1 + rente)^år'),
           (17, 'Startbeløp', None, 'in', KR2, 'c_pv', None), (18, 'Sluttbeløp', None, 'in', KR2, 'c_fv', None), (19, 'Antall år', None, 'in', N2, 'c_n', None),
           (20, 'Årlig rente som gir denne veksten', '=IFERROR((C18/C17)^(1/C19)-1,"")', 'ans', PCT, 'c_r', '(slutt / start)^(1 / år) − 1'),
           (21, 'Rente per år (for å finne antall år)', None, 'in', PCT, 'c_rate', None),
           (22, 'Antall år til sluttbeløpet er nådd', '=IFERROR(LN(C18/C17)/LN(1+C21),"")', 'ans', N2, 'c_aar', 'ln(slutt / start) / ln(1 + rente)')])

    m.sec(24, 'B. Like beløp hver periode (annuitet)')
    block([(25, 'Beløp per periode', None, 'in', KR2, 'd_c', None), (26, 'Rente per periode', None, 'in', PCT4, 'd_r', None), (27, 'Antall perioder', None, 'in', N2, 'd_n', None),
           (28, 'Betaling i starten av perioden? (1 = ja, 0 = nei)', None, 'in', '0', 'd_type', 'Vanlig er betaling i slutten av perioden: 0 eller tom.'),
           (29, 'Nåverdi', '=-PV(C26,C27,C25,0,C28)', 'ans', KR2, 'd_pv', '= −NÅVERDI(rente; perioder; beløp)'),
           (30, 'Sluttverdi', '=-FV(C26,C27,C25,0,C28)', 'ans', KR2, 'd_fv', '= −SLUTTVERDI(rente; perioder; beløp)'),
           (32, 'Nåverdi som skal fordeles på like beløp (valgfri)', None, 'in', KR2, 'e_pv', None), (33, 'Sluttverdi som skal nås med like beløp (valgfri)', None, 'in', KR2, 'e_fv', None),
           (34, 'Rente per periode', None, 'in', PCT4, 'e_r', None), (35, 'Antall perioder', None, 'in', N2, 'e_n', None),
           (36, 'Beløp per periode med denne nåverdien', '=IF(ISBLANK(C32),"",-PMT(C34,C35,C32))', 'ans', KR2, 'e_c_pv', '= −AVDRAG(rente; perioder; nåverdi)'),
           (37, 'Beløp per periode som gir denne sluttverdien', '=IF(ISBLANK(C33),"",-PMT(C34,C35,0,C33))', 'ans', KR2, 'e_c_fv', '= −AVDRAG(rente; perioder; 0; sluttverdi)')])

    m.sec(39, 'C. Evigvarende og voksende beløp')
    block([(40, 'Beløp det første året (om ett år)', None, 'in', KR2, 'f_c', None), (41, 'Avkastningskrav', None, 'in', PCT, 'f_r', None), (42, 'Årlig vekst (valgfri)', None, 'in', PCT, 'f_g', None),
           (43, 'Antall år, for voksende beløp i en avgrenset periode (valgfri)', None, 'in', N2, 'f_n', None),
           (44, 'Nåverdi av evigvarende like beløp', '=IFERROR(C40/C41,"")', 'ans', KR2, 'f_evig', 'Beløp / krav'),
           (45, 'Nåverdi av evigvarende beløp med vekst', '=IFERROR(C40/(C41-C42),"")', 'ans', KR2, 'f_vekst', 'Beløp første år / (krav − vekst). Kravet må være høyere enn veksten.'),
           (46, 'Nåverdi av voksende beløp i n år', '=IF(ISBLANK(C43),"",IF(C41=C42,C43*C40/(1+C41),C40/(C41-C42)*(1-((1+C42)/(1+C41))^C43)))', 'ans', KR2, 'f_ann',
            'Beløp / (krav − vekst) · (1 − ((1 + vekst) / (1 + krav))^n)')])

    m.sec(48, 'D. Ujevn kontantstrøm')
    P('B49', 'Avkastningskrav')
    P('C49', None, 'in', PCT, 'g_r')
    m.years(50, 'År', 3)
    P('B51', 'Kontantstrøm')
    for t in range(0, 11):
        P(f'{col(3 + t)}51', None, 'in', KR2, 'g_cf' if t == 0 else None)
    block([(53, 'Nåverdi av år 1 og utover', '=NPV(C49,D51:M51)', 'ans', KR2, 'g_nv1', '= NNV(krav; år 1 til 10)'),
           (54, 'Nåverdi med år 0', '=C51+C53', 'ans', KR2, 'g_nv', None),
           (55, 'Internrente', '=IFERROR(IRR(C51:M51),"")', 'ans', PCT, 'g_ir', 'Krever et negativt beløp i år 0.'),
           (56, 'Antall år beløpet skal fordeles på (valgfri)', None, 'in', '0', 'g_n', None),
           (57, 'Like årlige beløp med samme nåverdi som år 1 og utover', '=IF(ISBLANK(C56),"",-PMT(C49,C56,C53))', 'ans', KR2, 'g_ann', '= −AVDRAG(krav; år; nåverdi)')])
    return m


# ---------- Eksempler og kontrolltall ----------
# CASES[fane] = liste av (kilde, inndata, fasit). Første tilfelle står i fanen når boka åpnes.
# Fasit er {navn: (verdi, toleranse)} og er hentet fra løsningsforslagene slik de står i js/data/eksamen-*.js.
# varsel_…=True i fasiten betyr at eksempelet skal utløse den advarselen. Alle andre advarsler skal være tomme.
M = 1e6
CASES = {}
CASES['Mal WACC og skatt'] = [
    ('Eksamen 2024 oppgave 4 (AS Villmark). Fasit: WACC 10,9956 %, nåverdi etter skatt 1 325 475. Med salgsverdi 1 500 000 øker nåverdien med 763 962.',
     dict(rf=.03, rm=.10, beta=1.58, rg=.0493, gandel=.30, s=.22, inv=15.5 * M, a=.20, n=5, sv=0, akpct=.25,
          mengde=[8000, 10000, 25000, 25000, 20000], pris=650, vek=200, fast=500000,
          andre1_navn='Markedsføring', andre1=[-1.5 * M, -M, -M, -M, -M], andre2_navn='Lønn til to nye ansatte', andre2=[-M, -M]),
     dict(re=(.1406, 1e-9), wacc=(.1099562, 1e-7), nnv=(1325475, 1), ir=(.13404, 1e-5), nvspart=(2200311, 1), sv_effekt=(0, 1e-6))),
    ('Eksamen 2024 oppgave 4c: salgsverdi 1 500 000',
     dict(rf=.03, rm=.10, beta=1.58, rg=.0493, gandel=.30, s=.22, inv=15.5 * M, a=.20, n=5, sv=1.5 * M, akpct=.25,
          mengde=[8000, 10000, 25000, 25000, 20000], pris=650, vek=200, fast=500000,
          andre1=[-1.5 * M, -M, -M, -M, -M], andre2=[-M, -M]),
     dict(sv_effekt=(763962, 1), nnv=(2089437, 1), nnv_uten_sv=(1325475, 1))),
    ('Eksamen 2023 oppgave 4 (linser), med salgsverdi 1 000 000 fra 4c',
     dict(rf=.03, rm=.10, beta=1.33, rg=.04, gandel=.36, s=.22, inv=20 * M, a=.20, n=5, sv=M, akpct=.20,
          mengde=[300000, 400000, 500000, 500000, 400000], pris=48, vek=25, fast=2.5 * M, andre1=[..., ..., ..., -3.5 * M]),
     dict(re=(.1231, 1e-9), wacc=(.090016, 1e-7), nnv_uten_sv=(1044022, 1), sv_effekt=(551286, 1))),
    ('Eksamen 2025 oppgave 5, egen utregning etter oppgaveteksten: vekst i mengde, pris og faste kostnader, arbeidskapital i kroner',
     dict(rf=.03, rm=.10, beta=1.3, rg=.05, gandel=.50, s=.22, inv=10 * M, a=.20, n=5, sv=0,
          mengde=110000, mengde_vekst=.05, pris=60, pris_vekst=.02, vek=25, fast=1020000, fast_vekst=.02,
          andre1=[-625000, -500000], aknivaa=[M, 1.1 * M, 1.1 * M, 1.1 * M, 1.1 * M]),
     dict(re=(.121, 1e-9), wacc=(.08, 1e-9), nvspart=(1571429, 1), nnv=(1190977, 2))),
    ('Eksamen 2025 oppgave 5, løsningsforslagets forutsetninger: vekst også i variabel enhetskostnad, arbeidskapital 15 % av neste års omsetning',
     dict(rf=.03, rm=.10, beta=1.3, rg=.05, gandel=.50, s=.22, inv=10 * M, a=.20, n=5, sv=0, akpct=.15,
          mengde=100000, mengde_vekst=.05, pris=60, pris_vekst=.02, vek=25, vek_vekst=.03, fast=1020000, fast_vekst=.02),
     dict(nnv=(203081, 2))),
    ('Eksamen 2022 oppgave 4a: bare del A er fylt ut, resten av fanen er tom',
     dict(rf=.0289, rm=.10, beta=1.54, rg=.0545, gandel=.40, s=.22),
     dict(re=(.138394, 1e-6), wacc=(.10004, 5e-6), nnv=(0, 1e-9), nvspart=(0, 1e-9))),
]
A24 = [-10.9 * M, 3 * M, 3 * M, 3 * M, 3 * M, 3.9 * M]
B24 = [-13.9 * M, 3.8 * M, 3.8 * M, 3.8 * M, 3.8 * M, 4.7 * M]
P23 = dict(krav=.10, n=4, inv=8.5 * M, sv=1.8 * M, akpct=.20, mengde=[2400, 2800, 2800, 2400], pris=3400, vek=1900, fast=M,
           andre1_navn='Vedlikehold', andre1=[..., ..., -1.2 * M])
CASES['Mal Prosjekt'] = [
    ('Del A og B: eksamen 2023 oppgave 1. Fasit: nåverdi 455 916, internrente 11,79 %, laveste salgsverdi 1 132 493. '
     'Del C: eksamen 2024 oppgave 1 (maskin A og B). Fasit: A 1 031 189 og 13,51 %, B 1 063 819 og 12,87 %, lik nåverdi ved 10,42 %.',
     dict(P23, cfA=A24, cfB=B24, nA=5, nB=5),
     dict(nnv=(455916, 1), ir=(.1179, 5e-5), min_sv=(1132493, 1), nnvA=(1031189, 1), irA=(.1351, 5e-5), nnvB=(1063819, 1), irB=(.1287, 5e-5), fisher=(.1042, 5e-5))),
    ('Eksamen 2025 oppgave 1a: pris og variabel enhetskostnad år for år',
     dict(krav=.10, n=4, inv=4 * M, sv=0, akpct=.15, mengde=[2500, 3000, 3000, 2500], pris=[1400, 1400, 1300, 1200], vek=[500, 450, 450, 400], fast=800000),
     dict(nnv=(972333, 1), ir=(.1929, 5e-5), cf0=(-4525000, 1e-6), nnvA=(972333, 1))),
    ('Eksamen 2025 oppgave 1b: variabel enhetskostnad 50 lavere',
     dict(krav=.10, n=4, inv=4 * M, sv=0, akpct=.15, mengde=[2500, 3000, 3000, 2500], pris=[1400, 1400, 1300, 1200], vek=[450, 400, 400, 350], fast=800000),
     dict(nnv=(1408010, 1), maks_inv=(5408010, 1))),
    ('Eksamen 2018 oppgave 1: kritiske verdier',
     dict(krav=.10, n=5, inv=3 * M, sv=M, akpct=.20, mengde=[1000, 1300, 1300, 1300, 1000], pris=2700, vek=1620, fast=500000),
     dict(nnv=(310742, 1), ir=(.1271, 5e-5), maks_fast=(581973, 1), min_sv=(499548, 1), annuitet=(81973, 1))),
    ('Eksamen 2021 oppgave 1: to prosjekter med oppgitte kontantstrømmer',
     dict(kravC=.10, nA=6, nB=6, cfA=[-1330000, 303000, 478000, 528000, 508000, 468000, 408000], cfB=[-1670000, 480000, 515000, 540000, 555000, 530000, 575000]),
     dict(nnvA=(605057, 1), irA=(.2366, 5e-5), paybackA=(3.04, .005), nnvB=(630427, 1), irB=(.2171, 5e-5), paybackB=(3.24, .005), fisher=(.1262, 5e-5))),
    ('Eksamen 2025 oppgave 3d: tre maskiner med ulik levetid, årskostnad',
     dict(kravC=.10, nA=5, nB=7, nC=10, cfA=[-500000] + [-80000] * 5, cfB=[-700000] + [-50000] * 7, cfC=[-900000] + [-40000] * 10),
     dict(annA=(-211899, 1), annB=(-193784, 1), annC=(-186471, 1), nnvC=(-1145783, 1))),
]

ST = lambda xs: ('v', xs)
CASES['Mal Portefølje'] = [
    ('Eksamen 2025 oppgave 4 (aksjer oppgitt som kurser). Fasit: A 7,53 % og 18,83 %, B 9,00 % og 7,65 %, korrelasjon 0,83, portefølje 50/50 med 8,27 % og standardavvik 12,77 %.',
     dict(pA=ST([.20, .30, .15, .35]), startA=ST([100, 120, 95, 120]), sluttA=ST([120, 95, 120, 140]), startB=ST([50, 60, 60, 70]), sluttB=ST([60, 60, 70, 75]), wA=.5),
     dict(eA=(.0753, 5e-5), sA=(.1883, 5e-5), eB=(.09, 5e-5), sB=(.0765, 5e-5), covAB=(.011968, 1e-6), corrAB=(.831, 1e-3), ep=(.0827, 5e-5), sp=(.1277, 5e-5))),
    ('Eksamen 2024 oppgave 3: kursutfall, ukorrelerte aksjer',
     dict(pA=ST([.25, .5, .25]), startA=ST([100] * 3), sluttA=ST([140, 110, 80]), startB=ST([100] * 3), sluttB=ST([175, 100, 65]), rho=0, wA=.5),
     dict(eA=(.10, 1e-9), eB=(.10, 1e-9), varA=(.045, 1e-9), varB=(.16125, 1e-9), sA=(.2121, 5e-5), sB=(.4016, 5e-5), ep=(.10, 1e-9), sp=(.2271, 5e-5))),
    ('Eksamen 2023 oppgave 3: hver aksje med sin fordeling, kovarians 0, minimum varians',
     dict(pA=ST([.3, .4, .3]), pB=ST([.2, .5, .3]), rA=ST([-.10, .15, .20]), rB=ST([-.15, .09, .25]), rho=0, wA=.6),
     dict(eA=(.09, 1e-9), sA=(.1261, 5e-5), eB=(.09, 1e-9), sB=(.1386, 5e-5), ep=(.09, 1e-9), varp=(.008796, 1e-6), sp=(.0938, 5e-5), wmin=(.5470, 5e-5))),
    ('Eksamen 2021 oppgave 3: avkastning oppgitt, risikofri plassering',
     dict(pA=ST([.2, .5, .3]), rA=ST([.14, .12, -.04]), rB=ST([.12, .11, -.01]), rho=0, wA=.5, rf=.02, wrf=.3),
     dict(eA=(.076, 1e-9), sA=(.0763, 5e-5), eB=(.076, 1e-9), sB=(.0564, 5e-5), sp=(.0475, 5e-5), wmin=(.35, .005), smin=(.0454, 5e-5), rfEB=(.0592, 1e-9), rfSB=(.0395, 5e-5))),
    ('Eksamen 2020 oppgave 3: tre aksjer. Beta: kovarians = beta · markedets varians',
     dict(pA=ST([.3, .4, .3]), rA=ST([.10, .15, .10]), rB=ST([.10, .15, .10]), rC=ST([.10, .075, .20]), w3A=.5, w3B=0, wA=.5,
          sm=.22, betaK=1.65, rfK=.03, rmK=.10),
     dict(eA=(.12, 1e-9), sA=(.0245, 5e-5), eC=(.12, 1e-9), sC=(.0534, 5e-5), covAB=(.0006, 1e-9), corrAB=(1, 1e-9), covAC=(-.0009, 1e-9), corrAC=(-.6882, 5e-5),
          corrBC=(-.6882, 5e-5), e3=(.12, 1e-9), s3=(.0203, 5e-5), cov_fra_beta=(.07986, 1e-9), kravK=(.1455, 1e-9))),
]
CASES['Mal Obligasjon'] = [
    ('Eksamen 2024 oppgave 2 (tre obligasjoner, spotrenter oppgitt). Fasit: kurs 100,96, 102,84 og 106,23. Obligasjon C: durasjon 2,81 år og avkastning til forfall 4,72 %. '
     'Terminrente 5,00 % (år 1 til 2) og 5,25 % (år 2 til 3).',
     dict(spot=[.04, .045, .0475], paal=[100, 100, 100], kup=[.05, .06, .07], lop=[1, 2, 3], fa=1, fb=3),
     dict(kursA=(100.96, .005), kursB=(102.84, .005), kursC=(106.23, .005), durC=(2.81, .005), ytmC=(.0472, 5e-5), f1=(.0500, 5e-5), fab=(.05126, 5e-5))),
    ('Eksamen 2025 oppgave 2: én markedsrente, kurs i markedet 850, ny rente 4 %',
     dict(flat=.10, paal=1000, kup=.03, lop=3, mkursA=850, nyA=.04),
     dict(kursA=(825.92, .005), durA=(2.90, .005), ytmA=(.0892, 5e-5), nykursA=(972.25, .005))),
    ('Arbeidskrav 2025 (fra den opprinnelige malen): nullkupongobligasjoner, terminrenter og durasjon for 4-årig obligasjon med 6 % kupong',
     dict(zkurs=[92.56, 84.72, 76.66, 68.98], fa=2, fb=4, paal=100, kup=.06, lop=4),
     dict(zspot=(.0804, 5e-5), f1=(.0925, 5e-5), fab=(.1082, 5e-5), kursA=(88.36, .005), durA=(3.64, .005))),
]

L23 = dict(L=204401, r=.0634, aar=5, m=12, etab=3551, tg=65, rest=24, egenpmt=5000, rs=.22, rj=.025)
CASES['Mal Lån'] = [
    ('Del A og B: eksamen 2023 oppgave 2 (billån). Fasit: terminbeløp 3 984,04, effektiv årsrente 8,04 %, restgjeld 89 581,38, 18,87 måneder med 5 000 per måned, realrente etter skatt 3,68 %. '
     'Del C: eksamen 2019 oppgave 2d. Fasit: 10,38 %, 9,74 % og 9,31 %. Del D: kapitteloppgave 7.1c. Fasit: 27,43 %. '
     'Del E viser det samme billånet som serielån. Del F: eksamen 2025 oppgave 3a (rentefri kreditt). Fasit: 8,00 %.',
     dict(L23, nom=.0634, nomm=12, kl=M, kr=.07, kp=.003, km=4, kt=.02, kg=.6, ku=[.4, .5, .8], lr=.02, la=15, lb=45, ld=360,
          cm=15490, cb=49, cg=49, cn=6, cmm=12, c1=299, cs=15490),
     dict(pmt=(3984.04, .005), rente1=(1079.92, .005), avdrag1=(2904.12, .005), rente2=(1064.58, .005), avdrag2=(2919.46, .005), eff=(.0804, 5e-5),
          restgjeld=(89581.38, .01), nper=(18.87, .005), real=(.0368, 5e-5), keffA=(.1038, 5e-5), keffB=(.0974, 5e-5), keffC=(.0931, 5e-5),
          leff=(.2743, 5e-5), ceff=(.0800, 5e-5))),
    ('Eksamen 2022 oppgave 2: boliglån, restgjeld med 10 år igjen',
     dict(L=2975000, r=.0335, aar=20, m=12, etab=3200, tg=65, rest=120),
     dict(pmt=(17025.37, .005), bet=(17090.37, .005), rente1=(8305.21, .005), avdrag1=(8720.17, .005), efft=(.002837, 5e-7), eff=(.0346, 5e-5), restgjeld=(1734014, 1),
          varsel_sN=True)),   # 240 terminer: del E (det samme lånet som serielån) sier fra at den ikke regner så langt
    ('Eksamen 2022 oppgave 2e: 20 000 per måned fra start',
     dict(L=2975000, r=.0335, aar=20, m=12, etab=3200, tg=65, rest=240, egenpmt=20000),
     dict(restgjeld=(2975000, .01), nper=(192.48, .005), nperaar=(16.04, .005), varsel_sN=True)),
    ('Eksamen 2019 oppgave 2a–c: annuitetslån per måned, fastrente og serielån per år',
     dict(L=M, r=.04, aar=4, m=12, etab=1200, tg=100, rest=12, nyr=.035, sm=1),
     dict(efft=(.003570, 5e-7), eff=(.04369, 5e-6), restgjeld=(265168, 1), nvny=(265881, 1), kurs=(713, 1), seff=(.0407, 5e-5))),
    ('Eksamen 2019 oppgave 2a: avdragsfritt lån (løsningsforslaget regner uten termingebyr)',
     dict(L=M, r=.04, aar=4, m=12, etab=1200, tg=100, sm=1, stg=0, fri=3),
     dict(seff=(.0403, 5e-5))),
    ('Eksamen 2017 oppgave 1e–f: halvårlige terminer',
     dict(L=400000, r=.06, aar=4, m=2, etab=1500, tg=60),
     dict(pmt=(56983, 1), rente1=(12000, .01), avdrag1=(44983, 1), rente2=(10651, 1), avdrag2=(46332, 1), efft=(.0311, 5e-5), eff=(.0633, 5e-5))),
    ('Eksamen 2025 oppgave 3b–c: avbetaling over 24 måneder med etableringsgebyr. Kapitteloppgave 7.1d: betaling etter forfall',
     dict(cm=15490, cb=767.21, cg=49, cn=24, cmm=12, c1=499, lr=.02, la=15, lb=45, lt=.015, lc=60, ld=360),
     dict(cnom=(.1048, 5e-5), ceff=(.2256, 5e-5), cefft=(.0171, 5e-5), leff=(.3241, 5e-5))),
    ('Eksamen 2019 oppgave 2d: bare del C (kassekreditt) er fylt ut, resten av fanen er tom',
     dict(kl=M, kr=.07, kp=.003, km=4, kt=.02, kg=.6, ku=[.4, .5, .8]),
     dict(keffA=(.1038, 5e-5), keffB=(.0974, 5e-5), keffC=(.0931, 5e-5), pmt=(0, 1e-9))),
]
CASES['Mal Levetid'] = [
    ('Eksamen 2020 oppgave 2. Fasit: høyest nåverdi ved 4 år (1 074 940), høyest nåverdiannuitet ved 3 år (400 665).',
     dict(inv=800000, krav=.10, cf=[600000, 650000, 600000, 300000, 150000], sv=[550000, 450000, 350000, 200000, 50000]),
     dict(nnv1=(245455, 1), ann1=(270000, 1), nnv2=(654545, 1), ann2=(377143, 1), nnv3=(996394, 1), ann3=(400665, 1), nnv4=(1074940, 1), ann4=(339112, 1),
          nnv5=(1062522, 1), ann5=(280291, 1), opt1=(4, 0), opt2=(3, 0))),
    ('Eksamen 2018 oppgave 3',
     dict(inv=440000, krav=.10, cf=[200000, 160000, 120000, 80000, 40000], sv=[240000, 190000, 140000, 90000, 40000]),
     dict(nnv1=(-40000, 1), ann1=(-44000, 1), nnv2=(31074, 1), ann2=(17905, 1), nnv3=(69391, 1), ann3=(27903, 1), nnv4=(80320, 1), ann4=(25339, 1),
          nnv5=(68522, 1), ann5=(18076, 1), opt1=(4, 0), opt2=(3, 0), kjede=(279030, 5))),
]
CASES['Mal Rente'] = [
    ('Del A: eksamen 2017 oppgave 1a (fasit 3 325). Del B: eksamen 2017 oppgave 1d (fasit 142 996) og eksamen 2023 oppgave 1c (fasit 362 538). '
     'Del D: eksamen 2021 oppgave 1c (fasit 2 203 478 og 505 935 per år).',
     dict(a_pv=5000, a_r=.05, a_n=4, b_fv=5000, b_r=.06, b_n=7, c_pv=5000, c_fv=9120.74, c_n=10, c_rate=.07,
          d_c=30000, d_r=.07, d_n=6, e_pv=901578, e_fv=1200000, e_r=.10, e_n=3, f_c=282462, f_r=.033, f_g=0,
          g_r=.10, g_cf=[0, 375000, 550000, 600000, 580000, 540000, 400000], g_n=6),
     dict(a_fv=(6077.53, .01), b_pv=(3325.29, .01), c_r=(.06196, 5e-5), d_pv=(142996, 1), e_c_fv=(362538, 1), e_c_pv=(362538, 1), f_evig=(8559454.55, .01),
          g_nv1=(2203478, 1), g_ann=(505935, 1))),
    ('Evigvarende med vekst (fra den opprinnelige malen) og voksende annuitet mot ledd for ledd',
     dict(f_c=240172, f_r=.047, f_g=.015, f_n=3, d_c=1000, d_r=.05, d_n=10, d_type=1, c_pv=100, c_fv=200, c_rate=.07),
     dict(f_vekst=(7505375, .01), f_ann=(240172 / 1.047 + 240172 * 1.015 / 1.047 ** 2 + 240172 * 1.015 ** 2 / 1.047 ** 3, .01), d_pv=(8107.82, .01), d_fv=(13206.79, .01), c_aar=(10.2448, 5e-4))),
]

# Inndata utenfor det arket kan regne: (fane, inndata, cellene som da skal vise en advarsel). I alle eksemplene over skal de samme cellene være tomme.
VARSLER = [
    ('Mal WACC og skatt', dict(CASES['Mal WACC og skatt'][0][1], n=12), ['varsel_n', 'varsel_svar']),
    ('Mal Prosjekt', dict(P23, n=12), ['varsel_n', 'varsel_svar', 'varsel_nC']),   # prosjekt A i del C henter levetiden fra del A
    ('Mal Prosjekt', dict(kravC=.10, nA=5, nB=12, cfA=[-1000] + [300] * 5, cfB=[-1000] + [200] * 10), ['varsel_nC']),
    ('Mal Obligasjon', dict(flat=.10, paal=1000, kup=.03, lop=12), ['varsel_lop', 'varsel_svar']),
    ('Mal Lån', dict(L=M, r=.04, aar=10, m=12, etab=1200, tg=100), ['varsel_sN']),
    ('Mal Lån', dict(cm=15490, cb=300, cg=49, cn=72, cmm=12), ['varsel_cn']),
    ('Mal Portefølje', dict(pA=ST([.3, .4, .2]), rA=ST([.10, .15, .10]), rB=ST([.10, .15, .10])), ['varsel_p']),
]

BUILDERS = [mal_skatt, mal_portefolje, mal_prosjekt, mal_obligasjon, mal_laan, mal_levetid, mal_rente]


def build_mals(wb, example=True):
    """Lager alle malfanene i arbeidsboka. Med example=True fylles hver fane med sitt første eksempel."""
    out = []
    for b in BUILDERS:
        m = b(wb)
        if example:
            src, inputs, _ = CASES[m.name][0]
            apply(m.ws, m.a, inputs)
            txt = 'Tallene som står her nå: ' + src
            m.ws[m.a['eksempel']].value = txt
            width = sum((m.ws.column_dimensions[col(k)].width or 13) for k in range(2, m.ws[m.last + '1'].column + 1))
            m.ws.row_dimensions[5].height = max(14, int(-(-len(txt) * 1.05 // width)) * 13.5)
        out.append(m)
    return out
