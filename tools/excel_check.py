"""Kontrollerer malfanene i eksamensboka: bygger hver fane tom, legger inn tallene fra en eksamensoppgave,
lar LibreOffice regne ut formlene og sammenligner med fasiten i tools/excel_mal.py (CASES).
Til slutt kontrolleres filen som faktisk ligger ute (excel/OKAD221_eksamen.xlsx): tallene som er lagret i malfanene,
skal være eksempelets fasit, og ingen celle skal vise en feilverdi.

Kjøres fra roten: python3 tools/excel_check.py
Krever LibreOffice (soffice). Kontrollen sier fra og avslutter med feil hvis programmet mangler.
"""
import os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openpyxl import Workbook, load_workbook
import excel_mal as X


def recalc(paths, outdir):
    """Lar LibreOffice åpne filene, regne ut alle formler og lagre dem i outdir."""
    exe = shutil.which('soffice') or shutil.which('libreoffice')
    if not exe:
        return None
    env = dict(os.environ, HOME=tempfile.mkdtemp(prefix='lo-home-'))
    subprocess.run([exe, '--headless', '--calc', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', outdir] + paths,
                   check=True, capture_output=True, timeout=600, env=env)
    return [os.path.join(outdir, os.path.basename(p)) for p in paths]


def main():
    tmp = tempfile.mkdtemp(prefix='okad-mal-')
    jobs = []
    for b in X.BUILDERS:
        name = b(Workbook()).name
        for k, (src, inputs, expect) in enumerate(X.CASES[name]):
            wb = Workbook()
            m = b(wb)
            del wb['Sheet']
            X.apply(m.ws, m.a, inputs)
            path = os.path.join(tmp, f'{len(jobs):02d}.xlsx')
            wb.save(path)
            jobs.append((path, m, src, expect))
    out = recalc([j[0] for j in jobs], os.path.join(tmp, 'ut'))
    if out is None:
        print('LibreOffice (soffice) finnes ikke. Malfanene er ikke kontrollert.')
        sys.exit(2)
    bad = n = 0
    for (path, m, src, expect), res in zip(jobs, out):
        ws = load_workbook(res, data_only=True)[m.name]
        # Eksempelet som står i boka, skal ikke gi en eneste feilverdi. De andre eksemplene fyller bare ut delene de tester.
        first = src == X.CASES[m.name][0][0]
        errs = [c.coordinate for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('#')] if first else []
        if errs:
            bad += 1
            print(f'FEIL {m.name}: feilverdier i {errs[:8]} ({src})')
        for key, (want, tol) in expect.items():
            got = ws[m.a[key]].value
            n += 1
            if not isinstance(got, (int, float)) or abs(got - want) > tol:
                bad += 1
                print(f'FEIL {m.name} · {src}: {key} ({m.a[key]}) = {got!r}, fasit {want}')
    shutil.rmtree(tmp, ignore_errors=True)
    # Filen som lastes ned: de lagrede verdiene er det som vises i forhåndsvisning og beskyttet visning.
    book = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'excel', 'OKAD221_eksamen.xlsx')
    if not os.path.exists(book):
        bad += 1
        print('FEIL: excel/OKAD221_eksamen.xlsx finnes ikke. Kjør python3 tools/excel.py først.')
    else:
        wb = load_workbook(book, data_only=True)
        for b in X.BUILDERS:
            m = b(Workbook())
            src, _, expect = X.CASES[m.name][0]
            if m.name not in wb.sheetnames:
                bad += 1
                print(f'FEIL boka: fanen «{m.name}» mangler')
                continue
            ws = wb[m.name]
            errs = [c.coordinate for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('#')]
            if errs:
                bad += 1
                print(f'FEIL boka · {m.name}: feilverdier i {errs[:8]}')
            if src not in str(ws[m.a['eksempel']].value or ''):
                bad += 1
                print(f'FEIL boka · {m.name}: linjen om hvilket eksempel som står i fanen, mangler')
            for key, (want, tol) in expect.items():
                got = ws[m.a[key]].value
                n += 1
                if not isinstance(got, (int, float)) or abs(got - want) > tol:
                    bad += 1
                    print(f'FEIL boka · {m.name}: {key} ({m.a[key]}) = {got!r}, fasit {want}. Er boka bygget på nytt etter siste endring?')
    print(f'{len(jobs)} eksempler i {len(X.BUILDERS)} malfaner, {n} kontrolltall, {bad} avvik')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
