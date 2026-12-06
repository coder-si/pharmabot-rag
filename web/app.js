/* PharmaBot front end. No framework, no build step, no external requests. */
'use strict';
const $ = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
let STATS = null, DRUGS = [], CONDS = [], busy = false;

const EXAMPLES = [
  'What are the side effects of metformin?',
  'Which medicine is used for typhoid?',
  'Can I take ibuprofen with ramipril?',
  'Is azithromycin safe in pregnancy?',
  'Paracetamol vs ibuprofen',
  'Amoxicillin dose for children',
  'How should insulin glargine be stored?',
  'What is the boxed warning for ciprofloxacin?'
];
const EXAMPLES2 = [
  'dolo 650 kis kaam aati hai',          // Hinglish + Indian brand
  'side effects of metformine',          // misspelling
  'which medicine for high blood pressure',
  'how much paracetamol should I take for my fever',  // refused: personal advice
  'who won the IPL final'                // refused: out of scope
];
const IX_EXAMPLES = [
  'warfarin, clarithromycin',
  'sildenafil, nitroglycerin',
  'allopurinol, azathioprine',
  'metformin, iodinated contrast',
  'tramadol, sertraline',
  'spironolactone, telmisartan, ibuprofen'
];

/* ---------------- markdown-ish renderer (safe: escapes first) ------------- */
function esc(s) {
  return String(s).replace(/[&<>"']/g, c =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
function render(md) {
  let t = esc(md);
  t = t.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  t = t.replace(/(?<!\w)\[(\d+)\]/g, '<span class="cite" data-n="$1">$1</span>');
  // tables
  const lines = t.split('\n');
  const out = [];
  let i = 0;
  while (i < lines.length) {
    if (/^\s*\|/.test(lines[i]) && i + 1 < lines.length && /^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) {
      const rows = [];
      while (i < lines.length && /^\s*\|/.test(lines[i])) { rows.push(lines[i]); i++; }
      const cells = r => r.trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim());
      const head = cells(rows[0]);
      let html = '<table><thead><tr>' + head.map(h => `<th>${h}</th>`).join('') + '</tr></thead><tbody>';
      rows.slice(2).forEach(r => {
        html += '<tr>' + cells(r).map(c => `<td>${c}</td>`).join('') + '</tr>';
      });
      out.push(html + '</tbody></table>');
      continue;
    }
    out.push(lines[i]); i++;
  }
  t = out.join('\n');
  // lists + paragraphs
  t = t.split(/\n{2,}/).map(block => {
    if (/^<(table|ul)/.test(block.trim())) return block;
    if (/^\s*-\s/m.test(block)) {
      const items = block.split('\n').filter(l => l.trim());
      let html = '', open = false;
      items.forEach(l => {
        if (/^\s*-\s/.test(l)) {
          if (!open) { html += '<ul>'; open = true; }
          html += '<li>' + l.replace(/^\s*-\s/, '') + '</li>';
        } else {
          if (open) { html += '</ul>'; open = false; }
          html += '<p>' + l + '</p>';
        }
      });
      return html + (open ? '</ul>' : '');
    }
    return '<p>' + block.replace(/\n/g, '<br>') + '</p>';
  }).join('');
  return t;
}

/* ------------------------------- chat ----------------------------------- */
function bubbleClass(r) {
  if (r.status === 'refused') return r.reason === 'self_harm' || r.reason === 'emergency' ? 'safety' : 'refused';
  if (r.status === 'declined') return 'declined';
  return '';
}
function addUser(text) {
  $('#empty').classList.add('hidden');
  const el = document.createElement('div');
  el.className = 'msg me';
  el.innerHTML = `<div class="body-wrap"><div class="bubble">${esc(text)}</div></div>
                  <div class="av you">You</div>`;
  $('#thread').appendChild(el);
  scroll();
}
function addThinking() {
  const el = document.createElement('div');
  el.className = 'msg'; el.id = 'thinking';
  el.innerHTML = `<div class="av bot">Rx</div><div class="body-wrap"><div class="bubble">
    <span class="typing"><i></i><i></i><i></i></span>
    <span style="color:var(--dim);font-size:13px;margin-left:8px">searching the dataset</span>
    </div></div>`;
  $('#thread').appendChild(el); scroll();
}
function addBot(r) {
  const t = document.getElementById('thinking'); if (t) t.remove();
  const el = document.createElement('div');
  el.className = 'msg';
  const tags = [];
  if (r.status === 'answered') tags.push(`<span class="tag ok">answered</span>`);
  if (r.status === 'declined') tags.push(`<span class="tag">declined &mdash; low confidence</span>`);
  if (r.status === 'refused') tags.push(`<span class="tag ${r.reason === 'personal_advice' ? 'warn' : 'bad'}">refused &mdash; ${esc((r.reason || '').replace(/_/g, ' '))}</span>`);
  if (r.intent) tags.push(`<span class="tag info">${esc(r.intent.replace(/_/g, ' '))}</span>`);
  if (r.confidence != null) tags.push(`<span class="tag">confidence ${(r.confidence * 100).toFixed(0)}%</span>`);
  tags.push(`<span class="tag">${r.latency_ms} ms</span>`);
  if (r.engine) tags.push(`<span class="tag">${esc(r.engine)}</span>`);

  const notes = (r.notes || []).map(n => `<div class="note">${esc(n)}</div>`).join('');
  const srcs = (r.sources || []).length ? `<div class="sources">` + r.sources.map(s => `
      <details class="src" id="src-${s.n}">
        <summary><span class="n">${s.n}</span>
          <span class="nm">${esc(s.drug)}</span>
          <span style="color:var(--dim)">&middot; ${esc(s.section)}</span>
          <span class="sc"><span class="bar"><i style="width:${Math.round(s.score * 100)}%"></i></span>
            <span class="mini">${s.score.toFixed(2)}</span></span>
        </summary>
        <div class="tx">${esc(s.text)}</div>
      </details>`).join('') + `</div>` : '';

  el.innerHTML = `<div class="av bot">Rx</div><div class="body-wrap">
      <div class="bubble ${bubbleClass(r)}">${render(r.answer)}</div>
      <div class="meta">${tags.join('')}</div>
      ${notes}${srcs}
      <div class="mini" style="margin-top:9px">${esc(r.disclaimer || '')}</div>
    </div>`;
  $('#thread').appendChild(el);
  el.querySelectorAll('.cite').forEach(c => c.onclick = () => {
    const d = el.querySelector('#src-' + c.dataset.n);
    if (!d) return;
    d.open = true; d.classList.add('hl');
    d.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    setTimeout(() => d.classList.remove('hl'), 1600);
  });
  scroll();
  sidebar(r);
}
function scroll() { const p = $('#pane'); p.scrollTop = p.scrollHeight; }

async function ask(text) {
  if (busy || !text.trim()) return;
  busy = true; $('#send').disabled = true;
  addUser(text); addThinking();
  try {
    const res = await fetch('api/ask', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question: text })
    });
    addBot(await res.json());
  } catch (e) {
    addBot({ status: 'error', answer: 'Could not reach the PharmaBot server. Is it still running?', sources: [], latency_ms: 0, notes: [], detected: {}, trace: {} });
  }
  busy = false; $('#send').disabled = false; $('#q').focus();
}

/* ----------------------------- side panel ------------------------------- */
function sidebar(r) {
  const d = r.detected || {}, tr = r.trace || {};
  const steps = [
    ['1', 'Normalise', 'lower-case, de-accent, expand Hinglish and lay terms', true],
    ['2', 'Route intent', r.intent ? r.intent.replace(/_/g, ' ') : 'n/a', !!r.intent],
    ['3', 'Safety gate', r.gate === 'safety' ? 'blocked here' : 'passed', true],
    ['4', 'Hybrid retrieve', tr.rankers ? tr.rankers.join(' + ') + ` over ${tr.fused_pool || 0} chunks` : 'skipped', !!tr.rankers],
    ['5', 'Fuse + boost', tr.restricted_to_drugs && tr.restricted_to_drugs.length ? 'restricted to ' + tr.restricted_to_drugs.join(', ') : 'reciprocal rank fusion', !!tr.rankers],
    ['6', 'Relevance gate', r.status === 'declined' ? 'declined below threshold' : 'passed', r.status !== 'declined'],
    ['7', 'Compose + cite', r.engine || 'n/a', r.status === 'answered']
  ];
  $('#flow').innerHTML = steps.map(([i, t, s, ok]) =>
    `<div class="step ${ok ? 'done' : 'skip'}"><i class="ix">${i}</i>
      <span><b>${t}</b><br><span class="mini">${esc(s)}</span></span></div>`).join('');

  const chips = []
    .concat((d.medicines || []).map(m => `<span class="dt">${esc(m)}</span>`))
    .concat((d.sections || []).map(s => `<span class="dt sec">${esc(s)}</span>`))
    .concat((d.conditions || []).map(c => `<span class="dt cond">${esc(c)}</span>`));
  $('#blk-detect').style.display = chips.length ? '' : 'none';
  $('#detect').innerHTML = chips.join('') || '';

  if (r.confidence != null) {
    $('#blk-conf').style.display = '';
    const pct = Math.round(r.confidence * 100);
    const col = pct >= 70 ? 'var(--acc)' : pct >= 40 ? 'var(--warn)' : 'var(--bad)';
    $('#confbar').style.width = pct + '%';
    $('#confbar').style.background = col;
    $('#confval').textContent = pct + '%';
    $('#conflabel').textContent = pct >= 70 ? 'strong match' : pct >= 40 ? 'partial match' : 'weak match';
  } else { $('#blk-conf').style.display = 'none'; }

  if (tr.per_ranker_top) {
    $('#blk-rank').style.display = '';
    $('#rankers').innerHTML = Object.entries(tr.per_ranker_top).map(([n, rows]) =>
      `<div class="kv"><span>${esc(n)}</span><b class="mono">${rows[0] ? esc(rows[0].drug.split(' (')[0]) + ' / ' + esc(rows[0].section) : '-'}</b></div>`).join('');
  } else { $('#blk-rank').style.display = 'none'; }
}

/* ------------------------------- tabs ----------------------------------- */
function show(view) {
  $$('.tab[data-view]').forEach(t => t.classList.toggle('on', t.dataset.view === view));
  ['chat', 'interact', 'explorer', 'metrics'].forEach(v =>
    $('#view-' + v).classList.toggle('hidden', v !== view));
  if (view === 'explorer') explorer();
  if (view === 'metrics') metrics();
  location.hash = view === 'chat' ? '' : view;
}

/* --------------------------- interaction tab ---------------------------- */
async function checkIx() {
  const raw = $('#ix-input').value.split(',').map(s => s.trim()).filter(Boolean);
  if (raw.length < 2) {
    $('#ix-out').innerHTML = `<div class="ixcard">Enter at least two medicines, separated by commas.</div>`;
    return;
  }
  $('#ix-out').innerHTML = `<div class="ixcard"><span class="typing"><i></i><i></i><i></i></span></div>`;
  const res = await fetch('api/interactions', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ drugs: raw })
  }).then(r => r.json());
  let html = '';
  if (res.unknown && res.unknown.length) {
    html += `<div class="ixcard"><b>Not in the dataset:</b> ${esc(res.unknown.join(', '))}.
      The dataset covers ${STATS ? STATS.medicines : ''} medicines, so a pair involving one of
      these cannot be checked here.</div>`;
  }
  (res.pairs || []).forEach(p => {
    html += `<div class="ixcard"><h4>${esc(p.a)} &nbsp;+&nbsp; ${esc(p.b)}</h4>`;
    if (!p.findings.length) {
      html += `<div class="clean">No interaction listed in the dataset for this pair. That is not
        the same as proving the combination is safe &mdash; confirm with a pharmacist.</div>`;
    } else {
      p.findings.forEach(f => {
        html += `<div class="ixrow"><span class="sev ${esc(f.severity)}">${esc(f.severity.toUpperCase())}</span>
          <span>${esc(f.effect)}.<br><span class="mini">documented against ${esc(f.with)}</span></span></div>`;
      });
    }
    html += '</div>';
  });
  $('#ix-out').innerHTML = html || `<div class="ixcard">Nothing to compare.</div>`;
}

/* ----------------------------- explorer tab ----------------------------- */
async function explorer() {
  if (!DRUGS.length) {
    DRUGS = (await fetch('api/drugs').then(r => r.json())).drugs;
    CONDS = (await fetch('api/conditions').then(r => r.json())).conditions;
    $('#ex-prov').textContent = STATS ? STATS.provenance : '';
  }
  drawExplorer();
}
function drawExplorer() {
  const q = $('#ex-q').value.toLowerCase().trim();
  const mode = $('#ex-mode').value;
  const tbl = $('#ex-table');
  if (mode === 'drugs') {
    const rows = DRUGS.filter(d => !q ||
      d.name.toLowerCase().includes(q) || d.drug_class.toLowerCase().includes(q) ||
      d.brands.join(' ').toLowerCase().includes(q) || d.treats.join(' ').toLowerCase().includes(q));
    $('#ex-count').textContent = rows.length + ' / ' + DRUGS.length + ' medicines';
    tbl.innerHTML = `<thead><tr><th>Medicine</th><th>Class</th><th>Indian brands</th>
      <th>Mainly used for</th><th></th></tr></thead><tbody>` + rows.map(d => `
      <tr><td><span class="lk" data-q="what is ${esc(d.name)}">${esc(d.name)}</span></td>
          <td class="mini">${esc(d.drug_class)}</td>
          <td class="mini">${esc(d.brands.join(', ') || '-')}</td>
          <td class="mini">${esc(d.treats.slice(0, 3).join(', '))}</td>
          <td><span class="badge ${d.rx ? 'rx' : 'otc'}">${d.rx ? 'Rx' : 'OTC'}</span></td></tr>`).join('')
      + '</tbody>';
  } else {
    const rows = CONDS.filter(c => !q || c.condition.toLowerCase().includes(q));
    $('#ex-count').textContent = rows.length + ' / ' + CONDS.length + ' conditions';
    tbl.innerHTML = `<thead><tr><th>Condition</th><th>Medicines listed</th><th></th></tr></thead>
      <tbody>` + rows.map(c => `
      <tr><td><span class="lk" data-q="which medicine is used for ${esc(c.condition)}">${esc(c.condition)}</span></td>
          <td>${c.count}</td>
          <td class="mini">click to ask</td></tr>`).join('') + '</tbody>';
  }
  tbl.querySelectorAll('.lk').forEach(el => el.onclick = () => {
    show('chat'); $('#q').value = el.dataset.q; ask(el.dataset.q); $('#q').value = '';
  });
}

/* ------------------------------ metrics tab ----------------------------- */
function metrics() {
  if (!STATS) return;
  const m = [
    [STATS.medicines, 'Medicines', 'one curated dataset'],
    [STATS.chunks, 'Retrievable chunks', '2,450 sections, long ones split with overlap'],
    [STATS.words.toLocaleString(), 'Words of reference text', ''],
    [STATS.conditions, 'Conditions indexed', 'reverse lookup'],
    [STATS.interaction_pairs, 'Interaction pairs', 'structured table'],
    [STATS.brands_india, 'Indian brand names', 'recognised in queries'],
    [STATS.rankers.length, 'Retrieval rankers', STATS.rankers.join(' + ')],
    [STATS.load_seconds + 's', 'Engine load time', 'no model download']
  ];
  $('#m-grid').innerHTML = m.map(([v, l, e]) =>
    `<div class="metric"><b>${v}</b><span>${l}</span><em>${esc(e)}</em></div>`).join('');
  $('#m-report').textContent = STATS.dataset_report || 'Not generated yet.';
  if (STATS.evaluation) {
    $('#m-eval').textContent = JSON.stringify(STATS.evaluation, null, 2);
  }
}

/* -------------------------------- boot ---------------------------------- */
function chipRow(sel, items) {
  $(sel).innerHTML = items.map(t => `<button class="qchip">${esc(t)}</button>`).join('');
  $$(sel + ' .qchip').forEach(b => b.onclick = () => ask(b.textContent));
}
async function boot() {
  chipRow('#examples', EXAMPLES);
  chipRow('#examples2', EXAMPLES2);
  $('#ix-examples').innerHTML = IX_EXAMPLES.map(t => `<button class="qchip">${esc(t)}</button>`).join('');
  $$('#ix-examples .qchip').forEach(b => b.onclick = () => {
    $('#ix-input').value = b.textContent; checkIx();
  });

  $$('.tab[data-view]').forEach(t => t.onclick = () => show(t.dataset.view));
  $('#send').onclick = () => { const v = $('#q').value; $('#q').value = ''; autogrow(); ask(v); };
  $('#q').addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#send').click(); }
  });
  $('#q').addEventListener('input', autogrow);
  $('#clear').onclick = () => {
    $('#thread').innerHTML = ''; $('#empty').classList.remove('hidden');
    $('#flow').innerHTML = `<div class="step skip"><i class="ix">1</i><span>Ask a question to see the pipeline run.</span></div>`;
    ['#blk-detect', '#blk-conf', '#blk-rank'].forEach(s => $(s).style.display = 'none');
  };
  $('#ix-go').onclick = checkIx;
  $('#ix-input').addEventListener('keydown', e => { if (e.key === 'Enter') checkIx(); });
  $('#ex-q').addEventListener('input', drawExplorer);
  $('#ex-mode').addEventListener('change', drawExplorer);

  try {
    STATS = await fetch('api/stats').then(r => r.json());
    $('#n-med').textContent = STATS.medicines;
    $('#chip-rank').textContent = STATS.rankers.join(' + ');
    $('#chip-llm').textContent = 'llm: ' + STATS.llm;
    $('#sidestats').innerHTML = [
      ['Medicines', STATS.medicines], ['Retrievable chunks', STATS.chunks],
      ['Conditions', STATS.conditions], ['Interaction pairs', STATS.interaction_pairs],
      ['Indian brands', STATS.brands_india], ['Reference words', STATS.words.toLocaleString()]
    ].map(([k, v]) => `<div class="kv"><span>${k}</span><b>${v}</b></div>`).join('');
  } catch (e) { $('#chip-rank').textContent = 'server offline'; }

  const h = (location.hash || '').replace('#', '');
  if (['interact', 'explorer', 'metrics'].includes(h)) show(h);
  $('#q').focus();
}
function autogrow() {
  const t = $('#q'); t.style.height = 'auto';
  t.style.height = Math.min(140, t.scrollHeight) + 'px';
}
boot();
