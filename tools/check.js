/* Kjør: node tools/check.js  — laster alle skript og røyk-tester generatorer og data. */
const fs = require('fs'), path = require('path'), vm = require('vm');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script src="([^"?]+)/g)].map((m) => m[1]).filter((s) => !/app\.js$/.test(s));
const ctx = { console, Intl, Math, Number, String, Array, Object, JSON, Date, parseFloat, isFinite, isNaN };
ctx.globalThis = ctx; vm.createContext(ctx);
for (const s of scripts) vm.runInContext(fs.readFileSync(path.join(root, s), 'utf8'), ctx, { filename: s });
const O = ctx.OKAD; let bad = 0;
const N = +process.argv[2] || 300;
for (const g of O.gens) {
  for (let seed = 1; seed <= N; seed++) {
    let t;
    try { t = O.make(g.id, seed); } catch (e) { console.log('FEIL', g.id, seed, e.message); bad++; break; }
    const all = t.text + t.parts.map((p) => p.q + (p.sol || '') + (p.hint || '') + (p.points || []).join('')).join('');
    if (/NaN|undefined|Infinity|\[object/.test(all)) { console.log('UGYLDIG TEKST', g.id, seed, all.match(/.{40}(NaN|undefined|Infinity|\[object).{20}/)?.[0]); bad++; break; }
    for (const p of t.parts) {
      if (p.kind === 'num' && !Number.isFinite(p.answer)) { console.log('UGYLDIG SVAR', g.id, seed, p.label); bad++; }
      if (p.kind === 'num' && O.check(p, O.fmtAnswer(p)) !== 'ok') { console.log('FASIT SJEKKER IKKE SEG SELV', g.id, seed, p.label, O.fmtAnswer(p)); bad++; }
      if (p.kind === 'text' && !(p.points && p.points.length) && !p.sol) { console.log('MANGLER PUNKTER', g.id, p.label); bad++; }
    }
  }
}
console.log(`${O.gens.length} generatorer × ${N} frø`, bad ? `– ${bad} problemer` : '– OK');
if (O.exams) console.log('eksamener:', O.exams.map((e) => e.id + ':' + e.tasks.length).join(' '));
if (O.theory) console.log('teori-kapitler:', O.theory.map((c) => c.nr).join(','));
if (O.quiz) { const ids = O.quiz.map((q) => O.U.hash(q.q)), dup = ids.length - new Set(ids).size; console.log('quiz-spørsmål:', O.quiz.length, dup ? `– ${dup} like id-er` : '(unike id-er)'); if (dup) bad++;
  const badq = O.quiz.filter((q) => !Array.isArray(q.options) || q.options.length !== 4 || new Set(q.options).size !== 4 || !(q.correct >= 0 && q.correct <= 3) || !q.why); if (badq.length) { console.log('UGYLDIGE QUIZSPØRSMÅL:', badq.map((q) => q.q.slice(0, 50)).join(' | ')); bad++; } }

// «Kjenn igjen oppgaven»: merkingen i js/data/kjenn.js må peke på oppgaver, delspørsmål og grep som finnes, og signalordene må treffe teksten.
if (O.kjenn) { const K = O.kjenn, kb = bad;
  const plain = (h) => String(h || '').replace(/<(span|p) class="muted small">.*?<\/\1>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const at = (k) => { const m = /^(\d{4})-(\d+)([a-z]?)$/.exec(k), e = m && O.exams.find((x) => String(x.id) === m[1]), t = e && e.tasks.find((x) => String(x.nr) === m[2]); return t ? { t, p: m[3] ? t.parts.find((x) => x.label === m[3]) : null, part: !!m[3] } : null; };
  const hit = (sigs, s) => (sigs || []).filter((r) => { try { return new RegExp('(?:^|[^\\p{L}])(?:' + r + ')', 'iu').test(s); } catch (e) { console.log('KJENN: ugyldig uttrykk', r); bad++; return false; } });
  const fail = (...a) => { console.log('KJENN:', ...a); bad++; };
  const tKeys = Object.keys(K.typer).filter((k) => K.typer[k].sig);
  for (const k of tKeys) { const T = K.typer[k]; for (const f of ['navn', 'naar', 'start', 'mal', 'ov']) if (!T[f]) fail('typen', k, 'mangler', f);
    if (!O.genById[T.ov]) fail('typen', k, 'peker på en oppgavetype som ikke finnes:', T.ov);
    if (!(T.lik || []).length || T.lik.some((x) => !tKeys.includes(x) || x === k)) fail('typen', k, 'har ugyldig lik'); if (!Object.values(K.oppgaver).includes(k)) fail('typen', k, 'har ingen oppgaver'); }
  for (const [k, ty] of Object.entries(K.oppgaver)) { const f = at(k); if (!f || f.part || !tKeys.includes(ty)) { fail('oppgaven', k, 'finnes ikke eller har ukjent type', ty); continue; }
    const s = plain(f.t.text); if (s.length < 100) fail('oppgaven', k, 'har ingen innledning å vise'); if (hit(K.typer[ty].sig, s).length < 2) fail('oppgaven', k, 'har færre enn to signalord for', ty); }
  const used = {};
  for (const [k, g] of Object.entries(K.deler)) { const f = at(k), G = K.grep[g]; if (!f || !f.p || !G || !G.lik) { fail('delspørsmålet', k, 'finnes ikke eller har ukjent grep', g); continue; } used[g] = 1;
    if (!hit(G.sig, plain(f.p.q)).length) fail('delspørsmålet', k, 'har ingen signalord for', g); hit(G.ctx, plain(f.t.text)); }
  const gj = Object.values(K.grep).map((x) => x.gjor); if (new Set(gj).size !== gj.length) fail('to grep har samme svartekst');
  for (const [g, G] of Object.entries(K.grep)) { if (!G.gjor || /[.!?]$/.test(G.gjor)) fail('grepet', g, 'mangler svartekst, eller den slutter med punktum');
    if (!G.lik) { if (!g.startsWith('x-') || !G.aldri) fail('feilgrepet', g, 'mangler forklaring (aldri)'); if (!Object.values(K.grep).some((x) => (x.lik || []).includes(g))) fail('feilgrepet', g, 'brukes ikke'); continue; }
    for (const f of ['naar', 'slik', 'mal']) if (!G[f]) fail('grepet', g, 'mangler', f); if (!K.typer[G.g]) fail('grepet', g, 'har ukjent gruppe', G.g); if (!used[g]) fail('grepet', g, 'har ingen delspørsmål');
    if (G.lik.length < 3 || new Set(G.lik).size !== G.lik.length || G.lik.some((x) => !K.grep[x] || x === g)) fail('grepet', g, 'må ha minst tre ulike, gyldige feilsvar'); }
  // Feller i teksten: hver opplysning er et ordrett utdrag som finnes nøyaktig én gang, i ett avsnitt eller én tabellcelle, og utdragene overlapper ikke.
  const FT = K.fellerTyper || {}, FL = K.feller || {}; let nFelle = 0, nMed = 0;
  for (const [k, T] of Object.entries(FT)) if (!T.navn || !T.regel || !T.ord || /[.!?]$/.test(T.ord)) fail('felletypen', k, 'mangler navn, regel eller ord (ord uten punktum til slutt)');
  for (const [k, L] of Object.entries(FL)) { const f = /^\d{4}-\d+$/.test(k) && at(k); if (!f || !Array.isArray(L)) { fail('feller:', k, 'er ikke en oppgave som finnes'); continue; }
    const html = String(f.t.text || '').replace(/<(span|p) class="muted small">.*?<\/\1>/g, '').replace(/\u00a0|&nbsp;/g, ' '), sg = html.split(/<[^>]+>/), all = sg.join('\n'), spans = [];
    for (const x of L) { if (!x || !FT[x.k]) { fail('feller', k, 'har ukjent type', x && x.k); continue; } if (!x.h || !/[.!?]$/.test(x.h)) fail('feller', k, `«${x.t}» mangler forklaring`);
      const n = sg.reduce((a, g) => a + g.split(x.t).length - 1, 0); if (n !== 1) { fail('feller', k, `«${x.t}» finnes ${n} ganger i ett avsnitt (skal være 1)`); continue; }
      const i = all.indexOf(x.t); if (spans.some(([a, b]) => i < b && i + x.t.length > a)) fail('feller', k, `«${x.t}» overlapper en annen opplysning`); spans.push([i, i + x.t.length]); if (FT[x.k].ut) nFelle++; else nMed++; }
    if (!L.some((x) => x && FT[x.k] && FT[x.k].ut) || L.filter((x) => x && FT[x.k] && !FT[x.k].ut).length < 2) fail('feller', k, 'må ha minst én felle og minst to opplysninger som skal med'); }
  for (const k of Object.keys(FT)) if (!Object.values(FL).some((L) => L.some((x) => x.k === k))) fail('felletypen', k, 'brukes ikke');
  console.log('feller i teksten:', Object.keys(FL).length, 'tekster,', nFelle, 'feller og', nMed, 'opplysninger som skal med, i', Object.keys(FT).length, 'typer');
  console.log('kjenn igjen oppgaven:', Object.keys(K.oppgaver).length, 'hele oppgaver i', tKeys.length, 'typer,', Object.keys(K.deler).length, 'delspørsmål i', Object.keys(used).length, 'grep,', Object.values(K.grep).filter((x) => !x.lik).length, 'feilgrep', bad === kb ? '(gyldig merking)' : `– ${bad - kb} problemer`);
} else { console.log('KJENN: js/data/kjenn.js ble ikke lastet'); bad++; }

process.exit(bad ? 1 : 0);
