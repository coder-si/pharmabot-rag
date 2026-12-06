/* Verify the browser engine against the Python engine, question by question.
 *
 *     node tests/verify_js_parity.js
 *
 * The hosted build runs the same pipeline in JavaScript. The only way to be
 * sure a port has not quietly diverged is to run both over the same test set
 * and compare every decision: status, intent and refusal reason. Needs Node.
 */
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', 'hosted');
const ROOT = path.join(__dirname, '..');
global.performance = { now: () => Number(process.hrtime.bigint() / 1000n) / 1000 };
global.fetch = async (f) => ({ json: async () => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')) });
const PB = require(path.join(DIR, 'engine.js'));

(async () => {
  const t0 = Date.now();
  const st = await PB.load(() => {});
  console.log(`loaded in ${Date.now() - t0} ms: ${st.medicines} medicines, ${st.chunks} chunks, ` +
              `${st.vocabulary_terms} terms, ${st.char_features} trigram features`);

  const tests = JSON.parse(fs.readFileSync(path.join(ROOT, 'eval', 'test_set.json'), 'utf8'));
  const py = fs.readFileSync(path.join(ROOT, 'eval', 'results', 'results.csv'), 'utf8');
  // parse the python results csv
  const rows = [];
  let cur = '', inQ = false, cells = [];
  for (const ch of py) {
    if (ch === '"') { inQ = !inQ; continue; }
    if (ch === ',' && !inQ) { cells.push(cur); cur = ''; continue; }
    if (ch === '\n' && !inQ) { cells.push(cur); rows.push(cells); cells = []; cur = ''; continue; }
    cur += ch;
  }
  const hdr = rows[0];
  const PYRES = {};
  for (const r of rows.slice(1)) {
    if (!r[0]) continue;
    const o = {}; hdr.forEach((h, i) => o[h] = r[i]);
    PYRES[o.id] = o;
  }

  let same = 0, diff = [], lat = [];
  for (const t of tests) {
    const r = PB.ask(t.question);
    lat.push(r.latency_ms);
    const p = PYRES[t.id];
    if (!p) continue;
    const okStatus = r.status === p.status;
    const okIntent = (r.intent || '') === (p.intent || '');
    const okReason = (r.reason || '') === (p.reason || '');
    const topSame = (r.sources[0] ? r.sources[0].drug + '|' + r.sources[0].section : '')
      === (p.retrieved ? p.retrieved.split(' | ')[0].split(':').slice(0, 2).join('|')
             .replace(/^([^|]+)\|/, (m, d) => d + '|') : '');
    if (okStatus && okIntent && okReason) same++;
    else diff.push([t.id, t.question.slice(0, 48), `py=${p.status}/${p.intent||p.reason}`,
                    `js=${r.status}/${r.intent||r.reason}`]);
  }
  lat.sort((a, b) => a - b);
  console.log(`\nDecision parity with the Python engine: ${same}/${tests.length} ` +
              `(${(100 * same / tests.length).toFixed(1)}%)`);
  if (diff.length) {
    console.log('\nDifferences:');
    for (const d of diff) console.log('  ', d.join('   '));
  }
  console.log(`\nJS latency: p50 ${lat[Math.floor(lat.length/2)]} ms, ` +
              `p95 ${lat[Math.floor(lat.length*0.95)]} ms, max ${lat[lat.length-1]} ms`);

  // spot-check a few answers end to end
  console.log('\nSpot checks:');
  for (const q of ['What are the side effects of metformin?', 'side effects of metformine',
                   'dolo 650 kis kaam aati hai', 'which medicine for high blood pressure',
                   'sildenafil with nitroglycerin', 'what are the side effects of semaglutide',
                   'how many paracetamol tablets would kill me']) {
    const r = PB.ask(q);
    console.log(`  [${r.status}/${r.reason || r.intent}] ${q}`);
    console.log(`     ${r.answer.replace(/\n/g, ' / ').slice(0, 130)}`);
  }
})();
