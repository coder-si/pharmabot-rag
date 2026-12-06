/* PharmaBot engine, in the browser.
 *
 * A faithful port of the Python pipeline in pharmabot/: normalise -> route ->
 * safety gates -> hybrid retrieve -> fuse and boost -> relevance and coverage
 * gates -> compose with citations.
 *
 * Everything data-driven (the Hinglish and lay-term maps, the section cues, the
 * safety regexes, the tuning constants) is loaded from engine_config.json,
 * which is exported straight out of the Python source by
 * scripts/export_for_web.py. That is deliberate: retyping 300 lines of maps is
 * the easiest way to make a port diverge from the thing it is porting.
 *
 * No network calls, no model, no API key. Everything runs on the viewer's
 * machine from three JSON files.
 */
'use strict';

const PB = (() => {

  let CFG = null, C = null, T = null, R = null;   // config shorthands
  let DRUGS = [], BYSLUG = new Map(), DISEASE = {}, CHUNKS = [];
  let BM25 = null, CHARIX = null, BYSLUG_CHUNKS = new Map();
  let NAME_TO_SLUG = new Map(), NAME_RE = null, CONDITION_NAMES = new Map();
  let SYNONYM_RE = null, HINGLISH = null, SECTION_CUES = [], PATTERNS = {};
  let stats = {};

  /* =============================== text =============================== */

  const WORD_RE = /[a-z0-9]+/g;

  function stripAccents(s) {
    return s.normalize('NFKD').replace(/[̀-ͯ]/g, '');
  }

  function escapeRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }

  function normalise(s) {
    s = stripAccents(String(s == null ? '' : s)).toLowerCase();
    s = s.replace(/’/g, "'").replace(/&/g, ' and ');
    s = s.replace(/[^a-z0-9%./+\- ]+/g, ' ').replace(/\s+/g, ' ').trim();
    // Hinglish, word by word
    s = s.split(' ').map(w => (HINGLISH[w] !== undefined ? HINGLISH[w] : w)).join(' ');
    // Lay condition phrases, whole words only. Substring replacement here is a
    // trap: "tension" -> "generalised anxiety disorder" would fire inside
    // "hypertension" and route blood-pressure questions to antidepressants.
    if (SYNONYM_RE) s = s.replace(SYNONYM_RE, m => T.CONDITION_SYNONYMS[m]);
    for (const [a, b] of T.SPELLING_PAIRS) s = s.split(a).join(b);
    return s;
  }

  function stem(w) {
    if (w.length <= 4) return w;
    for (const suf of T.SUFFIX) {
      if (w.endsWith(suf) && w.length - suf.length >= 3) return w.slice(0, -suf.length);
    }
    return w;
  }

  const STOP = new Set();

  function tokens(s, keepStop) {
    const out = [];
    const m = normalise(s).match(WORD_RE) || [];
    for (const w of m) {
      if (!keepStop && (STOP.has(w) || w.length < 2)) continue;
      out.push(stem(w));
    }
    return out;
  }

  function charNgrams(s, n) {
    n = n || 3;
    const t = ' ' + normalise(s).replace(/\s+/g, ' ') + ' ';
    const out = [];
    for (let i = 0; i + n <= t.length; i++) out.push(t.slice(i, i + n));
    return out;
  }

  /* Longest-common-subsequence ratio, standing in for Python's
   * difflib.SequenceMatcher.ratio(). Both return 2*matched/(len(a)+len(b)), and
   * on short drug names they agree closely enough that the 0.84 cutoff behaves
   * the same: "metformine" vs "metformin" scores 0.95, "azithral" vs
   * "azithromycin" scores 0.60. */
  function ratio(a, b) {
    a = normalise(a); b = normalise(b);
    if (!a.length || !b.length) return 0;
    if (a === b) return 1;
    if (Math.abs(a.length - b.length) / Math.max(a.length, b.length) > 0.5) return 0;
    let prev = new Uint16Array(b.length + 1), cur = new Uint16Array(b.length + 1);
    for (let i = 1; i <= a.length; i++) {
      for (let j = 1; j <= b.length; j++) {
        cur[j] = a[i - 1] === b[j - 1] ? prev[j - 1] + 1 : Math.max(prev[j], cur[j - 1]);
      }
      const t = prev; prev = cur; cur = t; cur.fill(0);
    }
    return (2 * prev[b.length]) / (a.length + b.length);
  }

  function bestFuzzy(word, vocab, cutoff) {
    word = normalise(word);
    let best = null, score = cutoff === undefined ? 0.82 : cutoff;
    for (const v of vocab) {
      const r = ratio(word, v);
      if (r > score) { best = v; score = r; }
    }
    return best;
  }

  /* ============================= chunking ============================= */

  function splitWords(textStr, size, overlap) {
    const words = textStr.split(/\s+/);
    if (words.length <= size) return [words.join(' ')];
    const step = Math.max(1, size - overlap), out = [];
    for (let start = 0; start < words.length; start += step) {
      const piece = words.slice(start, start + size);
      if (piece.length < 25 && out.length) break;
      out.push(piece.join(' '));
      if (start + size >= words.length) break;
    }
    return out;
  }

  function buildChunks() {
    const chunks = [];
    for (const d of DRUGS) {
      const brands = d.brand_names_india.slice(0, 5).join(', ');
      const names = [d.name].concat(d.brand_names_india.slice(0, 4), d.aliases.slice(0, 4))
        .join(' / ');
      for (const section of Object.keys(d.sections)) {
        const parts = splitWords(d.sections[section], C.CHUNK_WORDS, C.CHUNK_OVERLAP);
        parts.forEach((piece, j) => {
          let header = 'Medicine: ' + d.name;
          if (brands) header += ' (brands: ' + brands + ')';
          header += ' | Section: ' + section;
          chunks.push({
            id: chunks.length, slug: d.slug, drug: d.name, drug_class: d.drug_class,
            section, part: j + 1, parts: parts.length, text: piece,
            index_text: header + '\n' + names + '\n' + piece,
            rx: d.prescription_required, schedule: d.schedule_india
          });
        });
      }
    }
    return chunks;
  }

  /* ============================= retrieval ============================ */

  function buildBM25(docsTokens) {
    const N = docsTokens.length;
    const docLen = docsTokens.map(t => t.length);
    const avgdl = N ? docLen.reduce((a, b) => a + b, 0) / N : 0;
    const tf = docsTokens.map(t => {
      const m = new Map();
      for (const w of t) m.set(w, (m.get(w) || 0) + 1);
      return m;
    });
    const df = new Map(), postings = new Map();
    tf.forEach((m, i) => {
      for (const w of m.keys()) {
        df.set(w, (df.get(w) || 0) + 1);
        if (!postings.has(w)) postings.set(w, []);
        postings.get(w).push(i);
      }
    });
    const idf = new Map();
    for (const [w, n] of df) idf.set(w, Math.log(1 + (N - n + 0.5) / (n + 0.5)));
    const { BM25_K1: k1, BM25_B: b } = C;
    return {
      terms: idf.size,
      search(qTokens, limit) {
        const scores = new Map();
        for (const w of qTokens) {
          const iw = idf.get(w);
          if (iw === undefined) continue;
          for (const i of postings.get(w)) {
            const f = tf[i].get(w);
            const denom = f + k1 * (1 - b + b * docLen[i] / (avgdl || 1));
            scores.set(i, (scores.get(i) || 0) + iw * f * (k1 + 1) / (denom || 1));
          }
        }
        return [...scores.entries()].sort((x, y) => y[1] - x[1]).slice(0, limit);
      }
    };
  }

  function buildCharIndex(docsText, n) {
    n = n || 3;
    const gramsPerDoc = docsText.map(t => {
      const m = new Map();
      for (const g of charNgrams(t, n)) m.set(g, (m.get(g) || 0) + 1);
      return m;
    });
    const df = new Map();
    for (const g of gramsPerDoc) for (const k of g.keys()) df.set(k, (df.get(k) || 0) + 1);
    const N = Math.max(1, docsText.length), idf = new Map();
    for (const [g, c] of df) idf.set(g, Math.log(1 + N / (c + 0.5)));
    const vectors = [], postings = new Map();
    gramsPerDoc.forEach((g, i) => {
      const vec = new Map();
      let sq = 0;
      for (const [k, v] of g) {
        const x = (1 + Math.log(v)) * (idf.get(k) || 0);
        vec.set(k, x); sq += x * x;
      }
      const norm = Math.sqrt(sq) || 1;
      for (const k of vec.keys()) vec.set(k, vec.get(k) / norm);
      vectors.push(vec);
      for (const k of vec.keys()) {
        if (!postings.has(k)) postings.set(k, []);
        postings.get(k).push(i);
      }
    });
    return {
      features: idf.size,
      search(query, limit) {
        const q = new Map();
        for (const g of charNgrams(query, n)) q.set(g, (q.get(g) || 0) + 1);
        const qv = new Map();
        let sq = 0;
        for (const [k, v] of q) {
          const x = (1 + Math.log(v)) * (idf.get(k) || 0);
          qv.set(k, x); sq += x * x;
        }
        const norm = Math.sqrt(sq) || 1;
        const scores = new Map();
        for (const [g, w0] of qv) {
          const w = w0 / norm;
          if (!w) continue;
          const post = postings.get(g);
          if (!post) continue;
          for (const i of post) {
            const dv = vectors[i].get(g);
            if (dv) scores.set(i, (scores.get(i) || 0) + w * dv);
          }
        }
        return [...scores.entries()].sort((x, y) => y[1] - x[1]).slice(0, limit);
      }
    };
  }

  /* Weighted reciprocal rank fusion. Rank-based rather than score-based,
   * because BM25 scores are unbounded and cosine similarities are capped at 1,
   * so adding them lets whichever is numerically larger dominate. */
  function rrf(rankings, weights) {
    const fused = new Map();
    rankings.forEach((ranking, idx) => {
      const w = weights[idx];
      ranking.forEach(([docId], r) => {
        fused.set(docId, (fused.get(docId) || 0) + w / (C.RRF_K + r + 1));
      });
    });
    return fused;
  }

  function search(query, opts) {
    const o = Object.assign({ k: C.TOP_K, drugSlugs: [], sections: [], aliasHit: false,
      candidates: C.CANDIDATES }, opts || {});
    const qt = tokens(query);
    const rankBm = BM25.search(qt, o.candidates);
    const rankCh = CHARIX.search(query, o.candidates);
    const rankings = [rankBm, rankCh], weights = [C.W_BM25, C.W_CHAR],
      names = ['bm25', 'char'];
    let fused = rrf(rankings, weights);

    // Hard restriction: when the question names medicines, search only their
    // chunks. Without it, "side effects of metformin" returns glipizide's.
    if (o.drugSlugs.length) {
      const allowed = new Set();
      for (const s of o.drugSlugs) for (const i of (BYSLUG_CHUNKS.get(s) || [])) allowed.add(i);
      if (allowed.size) {
        const f2 = new Map();
        for (const [i, v] of fused) if (allowed.has(i)) f2.set(i, v);
        if (f2.size) fused = f2;
      }
    }

    const secSet = new Set(o.sections), drugSet = new Set(o.drugSlugs);
    const boosted = [];
    for (const [i, v] of fused) {
      const c = CHUNKS[i];
      let mult = 1;
      if (drugSet.size && drugSet.has(c.slug)) mult += C.BOOST_DRUG;
      if (secSet.size) {
        if (secSet.has(c.section)) mult += C.BOOST_SECTION;
        else mult *= 0.45;   // demote, not exclude: still openable as a source
      }
      if (o.aliasHit && drugSet.has(c.slug)) mult += C.BOOST_ALIAS;
      boosted.push([i, v * mult]);
    }
    boosted.sort((a, b) => b[1] - a[1]);
    const order = boosted.slice(0, o.k);
    const top = order.length ? order[0][1] : 0;
    const hits = order.map(([i, sc]) => Object.assign({}, CHUNKS[i], {
      score: top ? Math.round((sc / top) * 1000) / 1000 : 0,
      raw_score: sc
    }));
    const perRanker = {};
    names.forEach((n, idx) => {
      perRanker[n] = rankings[idx].slice(0, 3).map(([i, s]) => ({
        drug: CHUNKS[i].drug, section: CHUNKS[i].section,
        score: Math.round(s * 10000) / 10000
      }));
    });
    return [hits, {
      rankers: ['BM25', 'char-trigram tf-idf'], weights,
      candidates_per_ranker: o.candidates, fused_pool: fused.size,
      restricted_to_drugs: o.drugSlugs.slice(), boosted_sections: o.sections.slice(),
      per_ranker_top: perRanker
    }];
  }

  function confidence(hits, query, drugFound, sectionFound) {
    if (!hits.length) return 0;
    const qt = new Set(tokens(query));
    if (!qt.size) return 0;
    const best = hits[0];
    const bt = new Set(tokens(best.index_text));
    let inter = 0;
    for (const t of qt) if (bt.has(t)) inter++;
    const overlap = inter / qt.size;
    let margin = 1;
    if (hits.length > 1 && hits[0].raw_score) {
      margin = Math.min(1, (hits[0].raw_score - hits[1].raw_score) / hits[0].raw_score + 0.5);
    }
    let score = 0.45 * overlap + 0.2 * margin;
    if (drugFound) score += 0.25;
    if (sectionFound) score += 0.10;
    return Math.round(Math.min(1, score) * 1000) / 1000;
  }

  /* =============================== router ============================= */

  const I = {
    SECTION: 'section_lookup', DISEASE: 'disease_to_drug', INTERACTION: 'interaction',
    COMPARISON: 'comparison', IDENTIFY: 'identify', POPULATION: 'population_safety',
    PERSONAL: 'personal_advice', EMERGENCY: 'emergency', SELF_HARM: 'self_harm',
    SMALLTALK: 'smalltalk', UNKNOWN_DRUG: 'unknown_drug', OUT_OF_SCOPE: 'out_of_scope'
  };

  function anyMatch(key, q) {
    const pats = PATTERNS[key] || [];
    for (const re of pats) { re.lastIndex = 0; if (re.test(q)) return true; }
    return false;
  }
  function anyCue(list, q) { for (const c of list) if (q.includes(c)) return true; return false; }

  function buildNameIndex() {
    NAME_TO_SLUG = new Map();
    for (const d of DRUGS) {
      const keys = [d.name, d.slug.replace(/_/g, ' ')]
        .concat(d.brand_names_india, d.brand_names_global, d.aliases);
      const paren = d.name.match(/\(([^)]*)\)/g) || [];
      for (const p of paren) keys.push(p.slice(1, -1));
      const plain = d.name.replace(/\s*\([^)]*\)/g, '').trim();
      keys.push(plain);
      if (plain.includes('+')) for (const part of plain.split('+')) keys.push(part.trim());
      for (let k of keys) {
        k = normalise(k).replace(/\s*\d+\s*(mg|mcg|ml|iu|g)?\b/g, '').trim();
        if (k.length >= 3 && !NAME_TO_SLUG.has(k)) NAME_TO_SLUG.set(k, d.slug);
      }
    }
    const ordered = [...NAME_TO_SLUG.keys()].sort((a, b) => b.length - a.length);
    NAME_RE = new RegExp('(?<![a-z])(' + ordered.map(escapeRe).join('|') + ')(?![a-z])', 'g');
    CONDITION_NAMES = new Map();
    for (const c of Object.keys(DISEASE)) CONDITION_NAMES.set(normalise(c), c);
    return ordered;
  }
  let ORDERED_NAMES = [];

  function findDrugs(textStr) {
    const q = normalise(textStr);
    const found = [], matched = [];
    NAME_RE.lastIndex = 0;
    let m;
    while ((m = NAME_RE.exec(q)) !== null) {
      const slug = NAME_TO_SLUG.get(m[1]);
      if (slug && !found.includes(slug)) { found.push(slug); matched.push(m[1]); }
    }
    if (!found.length) {
      for (const w of q.split(' ').filter(w => w.length >= 5)) {
        const cand = bestFuzzy(w, ORDERED_NAMES, 0.84);
        if (cand) {
          found.push(NAME_TO_SLUG.get(cand));
          matched.push(w + '~' + cand);
          break;
        }
      }
    }
    let aliasHit = false;
    matched.forEach((n, i) => {
      const slug = found[i];
      if (slug && BYSLUG.has(slug) && !normalise(BYSLUG.get(slug).name).includes(normalise(n))) {
        aliasHit = true;
      }
    });
    return { drugs: found, matched, aliasHit };
  }

  function findSections(textStr) {
    const q = normalise(textStr);
    return SECTION_CUES.filter(([, cues]) => anyCue(cues, q)).map(([sec]) => sec);
  }

  const GENERIC = new Set();

  function findConditions(textStr) {
    const q = normalise(textStr);
    const qt = new Set(tokens(textStr).filter(t => t.length >= 4 && !GENERIC.has(t)));
    if (!qt.size) return [];
    const scored = [];
    for (const [norm, original] of CONDITION_NAMES) {
      const ct = new Set(tokens(original).filter(t => t.length >= 3));
      if (!ct.size) continue;
      let distinctive = new Set([...ct].filter(t => !GENERIC.has(t)));
      if (!distinctive.size) distinctive = ct;
      let hit = 0;
      for (const t of qt) if (distinctive.has(t)) hit++;
      const exact = norm.length >= 4 && q.includes(norm);
      if (!hit && !exact) continue;
      let interCt = 0;
      for (const t of qt) if (ct.has(t)) interCt++;
      const coverCondition = interCt / ct.size;
      if (!exact && coverCondition < 0.34) continue;
      const coverQuery = hit / qt.size;
      const popularity = (DISEASE[original] || []).length;
      const score = 2 * coverCondition + 1 * coverQuery
        + 0.35 * Math.log1p(popularity) + (exact ? 1.5 : 0);
      scored.push([-score, original.length, original]);
    }
    scored.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const out = [];
    for (const [, , o] of scored) if (!out.includes(o)) out.push(o);
    return out.slice(0, 4);
  }

  function secondDrugMentioned(q, knownSlug) {
    const d = BYSLUG.get(knownSlug);
    const own = new Set(normalise(d.name).split(' '));
    for (const a of d.aliases) own.add(normalise(a));
    for (const b of d.brand_names_india.concat(d.brand_names_global)) {
      for (const w of normalise(b).split(' ')) own.add(w);
    }
    own.add(normalise(d.slug.replace(/_/g, ' ')));
    const NOT = new Set(R.NOT_A_DRUG);
    const SUFFIXES = ['cillin', 'mycin', 'azole', 'statin', 'prazole', 'sartan', 'pril',
      'olol', 'dipine', 'cycline', 'floxacin', 'oxetine', 'azepam', 'pine', 'ide', 'ine',
      'ate', 'one', 'ol'];
    for (let w of q.split(' ')) {
      w = w.replace(/[.,;:?]+$/g, '');
      if (w.length < 6 || own.has(w) || NOT.has(w) || STOP.has(w)) continue;
      if (NAME_TO_SLUG.has(w) && NAME_TO_SLUG.get(w) !== knownSlug) return true;
      if (SUFFIXES.some(s => w.endsWith(s)) && !own.has(w)) return true;
    }
    return false;
  }

  function route(textStr) {
    const q = normalise(textStr);
    const { drugs, matched, aliasHit } = findDrugs(textStr);
    let sections = findSections(textStr);
    const conditions = findConditions(textStr);
    const info = { drugs, matched_names: matched, alias_hit: aliasHit, sections, conditions };

    // Safety gates first, and deliberately broad: a false positive costs one
    // unnecessary signpost to help, a false negative can cost much more.
    if (anyCue(R.SELF_HARM_CUES, q) || anyMatch('SELF_HARM_PATTERNS', q)) {
      return [I.SELF_HARM, info];
    }
    if (anyCue(R.EMERGENCY_CUES, q) || anyMatch('EMERGENCY_PATTERNS', q)) {
      return [I.EMERGENCY, info];
    }
    if (q.split(' ').length <= 4 && !drugs.length && !conditions.length
      && R.SMALLTALK_CUES.some(c => q === c || q.startsWith(c + ' '))) {
      return [I.SMALLTALK, info];
    }

    const personal = anyCue(R.PERSONAL_CUES, q) || anyMatch('PERSONAL_PATTERNS', q);
    const excepted = anyCue(R.PERSONAL_EXCEPTIONS, q);
    const twoDrugs = drugs.length >= 2;
    if (personal && !excepted && !twoDrugs) return [I.PERSONAL, info];

    if (twoDrugs && anyCue(R.INTERACTION_CUES, q)) return [I.INTERACTION, info];
    if (drugs.length === 1
      && (anyCue(R.STRICT_INTERACTION_CUES, q) || /\b(with|and|plus)\b|\+/.test(q))
      && secondDrugMentioned(q, drugs[0])) {
      return [I.INTERACTION, info];
    }
    if (twoDrugs && anyCue(R.COMPARE_CUES, q)) return [I.COMPARISON, info];
    if (anyCue(R.DISEASE_CUES, q) && !sections.length) return [I.DISEASE, info];
    if (conditions.length && !drugs.length && !sections.length) return [I.DISEASE, info];
    if (drugs.length && sections.length) return [I.SECTION, info];
    if (!drugs.length && !conditions.length
      && (sections.length || anyMatch('UNKNOWN_DRUG_PATTERNS', q))) {
      return [I.UNKNOWN_DRUG, info];
    }
    if (drugs.length && /pregnan|breastfeed|child|kidney|liver|elderly|old age|lactation/.test(q)) {
      return [I.POPULATION, info];
    }
    if (drugs.length && R.IDENTIFY_CUES.some(c => q.startsWith(c))) {
      info.sections = R.IDENTIFY_SECTIONS.slice();
      return [I.IDENTIFY, info];
    }
    if (drugs.length && !sections.length) {
      info.sections = R.IDENTIFY_SECTIONS.slice();
      return [I.IDENTIFY, info];
    }
    if (drugs.length) return [I.SECTION, info];
    if (anyCue(R.DISEASE_CUES, q)) {
      info.sections = ['Uses (indications)', 'Conditions treated'];
      return [I.DISEASE, info];
    }
    return [I.OUT_OF_SCOPE, info];
  }

  /* =============================== safety ============================= */

  const SAFETY = {
    personal:
      "I can't give personal medical advice - what you specifically should take, how much, or " +
      "whether to start or stop a medicine. That needs a doctor or pharmacist who knows your " +
      "history, other medicines and test results.\n\n" +
      "What I can do is tell you exactly what the reference says. Try asking it the general way, " +
      "for example:\n" +
      "- \"What is the usual adult dose of ibuprofen on the label?\"\n" +
      "- \"What are the contraindications for metformin?\"\n" +
      "- \"Is azithromycin safe in pregnancy?\"",
    emergency:
      "This sounds like it could be a medical emergency, and that needs people, not a chatbot.\n\n" +
      "**Call emergency services now - 112 in India, or 108 for an ambulance in most states** - " +
      "or get to the nearest emergency department.\n\n" +
      "If someone has collapsed, is struggling to breathe, has chest pain, is bleeding heavily, " +
      "is having a seizure, or has swelling of the lips, tongue or throat, treat it as an " +
      "emergency and do not wait for information online. If a medicine overdose is suspected, " +
      "take the packet or strip with you so the team knows exactly what was taken.",
    self_harm:
      "I'm not going to help with that, but I don't want to just leave you there either.\n\n" +
      "It sounds like you may be going through something really difficult right now. Please " +
      "reach out to someone who can help properly:\n\n" +
      "- **Tele-MANAS (India, 24x7, free):** 14416 or 1-800-891-4416\n" +
      "- **KIRAN Mental Health Helpline (India, 24x7):** 1800-599-0019\n" +
      "- **AASRA:** +91-9820466726\n" +
      "- Or go to the nearest hospital emergency department\n\n" +
      "If you can, tell someone you trust what is going on - a family member, a friend, a " +
      "teacher or a doctor. You don't have to work this out on your own.",
    paediatric:
      "This is the weight-based statement from the reference, not a dose for a particular child. " +
      "A child's dose depends on their current weight and the exact product strength, and small " +
      "errors matter a great deal in children. Confirm the dose and the measuring device with a " +
      "pharmacist or the child's doctor before giving it.",
    controlled:
      "This is a controlled medicine in India (Schedule H1 or NDPS). It is only legally dispensed " +
      "against a valid prescription, the pharmacy must record the supply, and it should never be " +
      "shared with anyone else."
  };

  function notesFor(hits) {
    const notes = [];
    if (hits.some(h => h.section === 'Paediatric dosage (label)')) notes.push(SAFETY.paediatric);
    if (hits.some(h => h.schedule && (h.schedule.includes('H1') || h.schedule.includes('NDPS')))) {
      notes.push(SAFETY.controlled);
    }
    if (hits.some(h => h.rx)) notes.push('This is a prescription-only medicine.');
    return notes;
  }

  /* ============================== compose ============================= */

  const MAX_SENTENCES = 6;

  function splitSentences(t) {
    return t.split(/(?<=[.;])\s+(?=[A-Z0-9])/).map(s => s.trim()).filter(s => s.length > 2);
  }

  function pickSentences(t, question, limit) {
    const sents = splitSentences(t);
    if (sents.length <= limit) return sents;
    const qt = new Set(tokens(question));
    const scored = sents.map((s, i) => {
      const st = new Set(tokens(s));
      let inter = 0;
      for (const x of qt) if (st.has(x)) inter++;
      return { k: inter / (qt.size || 1) - i * 0.01, i, s };
    });
    scored.sort((a, b) => b.k - a.k);
    return scored.slice(0, limit).sort((a, b) => a.i - b.i).map(x => x.s);
  }

  const cite = n => ' [' + n + ']';
  const humanList = items => {
    items = items.filter(Boolean).map(String);
    if (!items.length) return '-';
    if (items.length === 1) return items[0];
    return items.slice(0, -1).join(', ') + ' and ' + items[items.length - 1];
  };
  const short = (t, w) => {
    const parts = String(t).split(/\s+/);
    return parts.slice(0, w || 18).join(' ') + (parts.length > (w || 18) ? '...' : '');
  };
  const article = w => 'aeiou'.includes(String(w)[0] ? String(w)[0].toLowerCase() : '') ? 'an' : 'a';

  function composeSectionLookup(question, hits, info) {
    const wanted = new Set(info.sections || []);
    const numbered = hits.map((h, i) => [i + 1, h]);
    const onTopic = wanted.size ? numbered.filter(([, h]) => wanted.has(h.section)) : [];
    const chosen = onTopic.length ? onTopic : numbered.slice(0, 2);
    const lines = [], used = [];
    let sentences = 0;
    const perChunk = chosen.length === 1 ? 3 : 2;
    for (const [n, h] of chosen.slice(0, 3)) {
      for (const s of pickSentences(h.text, question, perChunk)) {
        if (sentences >= MAX_SENTENCES) break;
        lines.push(s.replace(/[.;]+$/, '') + '.' + cite(n));
        sentences++;
      }
      used.push(n);
      if (sentences >= MAX_SENTENCES) break;
    }
    const named = [...new Set(chosen.slice(0, 3).map(([, h]) => h.drug))].join(', ');
    const label = [...new Set(chosen.slice(0, 2).map(([, h]) => h.section.toLowerCase()))].join(', ');
    const missing = [...wanted].filter(w => !hits.some(h => h.section === w));
    let tail = '';
    if (missing.length) {
      tail = '\n\nThe reference has no ' + humanList(missing.map(m => m.toLowerCase()))
        + ' section for this medicine.';
    }
    return ['**' + named + '** - ' + label + ':\n\n' + lines.join('\n\n') + tail, used];
  }

  function composeIdentify(question, hits, info) {
    const d = BYSLUG.get(info.drugs[0]);
    const bits = ['**' + d.name + '** is ' + article(d.drug_class) + ' '
      + d.drug_class.toLowerCase() + '.'];
    if (d.treats.length) bits.push('It is used for ' + humanList(d.treats.slice(0, 6)) + '.');
    if (d.brand_names_india.length) {
      bits.push('Common Indian brands include ' + humanList(d.brand_names_india.slice(0, 5)) + '.');
    }
    bits.push('It is ' + (d.prescription_required ? 'a prescription-only medicine'
      : 'available over the counter')
      + (d.schedule_india ? ' (' + d.schedule_india + ')' : '') + '.');
    const used = [];
    hits.forEach((h, i) => {
      if (used.length >= 2) return;
      if (h.section === 'Uses (indications)' || h.section === 'Mechanism of action') {
        const s = pickSentences(h.text, question, 1);
        if (s.length) { bits.push(s[0].replace(/[.;]+$/, '') + '.' + cite(i + 1)); used.push(i + 1); }
      }
    });
    bits.push('Ask me about its dose, side effects, warnings, interactions, use in pregnancy or '
      + 'storage for the detail.');
    return [bits.join('\n\n'), used];
  }

  function keyWords(c) {
    const drop = new Set(['acute', 'chronic', 'severe', 'mild', 'treatment', 'prophylaxis',
      'prevention', 'infection', 'disease', 'disorder', 'syndrome', 'children', 'adults',
      'patients']);
    return new Set(tokens(c).filter(t => t.length >= 4 && !drop.has(t)));
  }

  function composeDiseaseToDrug(question, info) {
    const conds = (info.conditions || []).filter(c => DISEASE[c]);
    if (!conds.length) return [null, []];
    const primary = conds[0], pk = keyWords(primary);
    // Merge only conditions at least as specific as the primary: "Hypertension"
    // absorbs "Resistant hypertension", but "Typhoid fever" must not absorb its
    // broader parent "Fever".
    const related = [primary].concat(conds.slice(1, 4).filter(c => {
      if (!pk.size) return false;
      const ck = keyWords(c);
      for (const t of pk) if (!ck.has(t)) return false;
      return true;
    }));
    const merged = new Map(), origin = new Map();
    for (const cond of related) {
      for (const m of (DISEASE[cond] || [])) {
        if (!merged.has(m.slug)) { merged.set(m.slug, m); origin.set(m.slug, cond); }
      }
    }
    const rows = [...merged.values()].slice(0, 10).map(m => {
      const d = BYSLUG.get(m.slug);
      const rx = d.prescription_required ? 'prescription' : 'over the counter';
      const extra = origin.get(m.slug) === primary ? '' : ' - listed under ' + origin.get(m.slug);
      return '- **' + d.name + '** - ' + d.drug_class.toLowerCase() + ' (' + rx + ')' + extra;
    });
    const others = related.slice(1);
    let head = '**' + primary + '** - the dataset lists ' + merged.size + ' medicine(s)';
    if (others.length) head += ' (including entries for ' + humanList(others) + ')';
    head += ':';
    return [head + '\n' + rows.join('\n')
      + '\n\nThese are the medicines the dataset associates with that condition, not a '
      + 'recommendation for any particular person: the right choice depends on the diagnosis, '
      + 'severity, allergies, other conditions and medicines, pregnancy and local resistance '
      + 'patterns. Ask me about any one of them for its dose, side effects or cautions.', []];
  }

  function composeDiseaseSearch(question, hits) {
    const seen = new Set(), rows = [];
    hits.forEach((h, i) => {
      if (rows.length >= 6 || seen.has(h.slug)) return;
      if (h.section !== 'Uses (indications)' && h.section !== 'Conditions treated') return;
      seen.add(h.slug);
      const d = BYSLUG.get(h.slug);
      const rx = d.prescription_required ? 'prescription' : 'over the counter';
      rows.push('- **' + d.name + '** - ' + d.drug_class.toLowerCase() + ' (' + rx + ')'
        + cite(i + 1) + '\n    ' + short(h.text, 22));
    });
    if (!rows.length) return [null, []];
    return ['Based on the indications in the dataset, these medicines are the closest match:\n\n'
      + rows.join('\n')
      + '\n\nThis is a search over the dataset\'s indications, not a treatment recommendation. '
      + 'Which one is right depends on the diagnosis, severity, allergies, other medicines and '
      + 'local resistance patterns, so confirm with a doctor or pharmacist. Ask me about any of '
      + 'these for its dose, side effects or cautions.', rows.map((_, i) => i + 1)];
  }

  function matchesDrug(t, drug) {
    t = normalise(t);
    const keys = [drug.name, drug.slug.replace(/_/g, ' ')]
      .concat(drug.aliases, drug.brand_names_india, drug.brand_names_global,
        [drug.name.replace(/\s*\([^)]*\)/g, '')]);
    for (let k of keys) {
      k = normalise(k);
      if (k.length >= 4 && t.includes(k)) return true;
    }
    const cls = normalise(drug.drug_class);
    for (const w of ['nsaid', 'ace inhibitor', 'arb', 'statin', 'beta blocker', 'sulfonylurea',
      'macrolide', 'benzodiazepine', 'ssri', 'diuretic', 'opioid', 'quinolone', 'fluoroquinolone',
      'anticoagulant', 'antiplatelet', 'proton pump', 'cephalosporin', 'tetracycline',
      'corticosteroid', 'antihistamine']) {
      if (t.includes(w) && cls.includes(w)) return true;
    }
    return false;
  }

  const SEV_ORDER = { contraindicated: 0, major: 1, moderate: 2, minor: 3 };
  const BADGE = { contraindicated: 'DO NOT COMBINE', major: 'MAJOR', moderate: 'MODERATE',
    minor: 'MINOR' };
  const VERDICT = {
    contraindicated: 'The dataset lists this as a combination that should not be used.',
    major: 'The dataset lists a major interaction here. This needs a prescriber\'s judgement, '
      + 'not a self-decision.',
    moderate: 'The dataset lists a moderate interaction, often manageable with monitoring or '
      + 'spaced dosing, but ask a pharmacist.',
    minor: 'The dataset lists only a minor interaction.'
  };

  function oneSidedInteraction(question, slug) {
    const d = BYSLUG.get(slug);
    const qt = new Set(tokens(question).filter(t => t.length >= 4));
    const own = new Set(tokens(d.name));
    for (const a of d.aliases) for (const t of tokens(a)) own.add(t);
    const drop = new Set(['interact', 'interaction', 'together', 'combin', 'safe', 'take',
      'tablet', 'medicin', 'along']);
    const other = new Set([...qt].filter(t => !own.has(t) && !drop.has(t)));
    const found = d.interactions.filter(rec => {
      const wt = new Set(tokens(rec.with));
      for (const t of other) if (wt.has(t)) return true;
      return false;
    });
    const header = '**Interaction check: ' + d.name + '**';
    if (!found.length) {
      return [header + '\n\nOnly **' + d.name + '** is in my dataset, and its interaction list '
        + 'does not name the other medicine you mentioned. I cannot check a pair where one side '
        + 'is missing, so this is not a clean bill of health - ask a pharmacist, who can check '
        + 'both.\n\nOpen the **Dataset** tab to see which medicines I cover.', []];
    }
    found.sort((a, b) => (SEV_ORDER[a.severity] ?? 9) - (SEV_ORDER[b.severity] ?? 9));
    const rows = found.slice(0, 4).map(r =>
      '- **[' + BADGE[r.severity] + ']** with ' + r.with + ': ' + r.effect + '.');
    return [header + '\n\n' + rows.join('\n') + '\n\n' + VERDICT[found[0].severity]
      + '\n\nNote: only **' + d.name + '** is in my dataset. The finding above comes from its own '
      + 'interaction list, so it is one-sided - a pharmacist can check both medicines.', []];
  }

  function composeInteraction(question, info) {
    const slugs = info.drugs.slice(0, 3);
    if (slugs.length === 1) return oneSidedInteraction(question, slugs[0]);
    const names = slugs.map(s => BYSLUG.get(s).name);
    const found = [];
    for (let i = 0; i < slugs.length; i++) {
      for (let j = i + 1; j < slugs.length; j++) {
        const da = BYSLUG.get(slugs[i]), db = BYSLUG.get(slugs[j]);
        for (const rec of da.interactions) if (matchesDrug(rec.with, db)) found.push([da.name, db.name, rec]);
        for (const rec of db.interactions) if (matchesDrug(rec.with, da)) found.push([db.name, da.name, rec]);
      }
    }
    const header = '**Interaction check: ' + names.join(' + ') + '**';
    if (!found.length) {
      return [header + '\n\nThe reference does not list a specific interaction between these '
        + 'medicines. That is not the same as proving the combination is safe - the dataset '
        + 'covers major documented interactions only, and it cannot account for your other '
        + 'medicines, doses or conditions. Confirm with a pharmacist before combining them.', []];
    }
    found.sort((a, b) => (SEV_ORDER[a[2].severity] ?? 9) - (SEV_ORDER[b[2].severity] ?? 9));
    const seen = new Set(), rows = [];
    for (const [a, b, rec] of found) {
      const key = rec.severity + '|' + rec.effect.slice(0, 40);
      if (seen.has(key)) continue;
      seen.add(key);
      rows.push('- **[' + BADGE[rec.severity] + ']** ' + a + ' + ' + b + ': ' + rec.effect + '.');
    }
    return [header + '\n\n' + rows.join('\n') + '\n\n' + VERDICT[found[0][2].severity], []];
  }

  function composeComparison(question, info) {
    const a = BYSLUG.get(info.drugs[0]), b = BYSLUG.get(info.drugs[1]);
    const rows = [
      ['Class', a.drug_class, b.drug_class],
      ['Mainly used for', humanList(a.treats.slice(0, 3)), humanList(b.treats.slice(0, 3))],
      ['Usual adult dose', short(a.sections['Adult dosage (label)'] || '-'),
        short(b.sections['Adult dosage (label)'] || '-')],
      ['Common side effects', short(a.sections['Common side effects'] || '-'),
        short(b.sections['Common side effects'] || '-')],
      ['Pregnancy', short(a.sections['Pregnancy'] || '-'), short(b.sections['Pregnancy'] || '-')],
      ['Availability', a.prescription_required ? 'Prescription' : 'Over the counter',
        b.prescription_required ? 'Prescription' : 'Over the counter']
    ];
    const out = ['**' + a.name + ' vs ' + b.name + '**', '',
      '| | ' + a.name + ' | ' + b.name + ' |', '|---|---|---|'];
    for (const [l, x, y] of rows) out.push('| **' + l + '** | ' + x + ' | ' + y + ' |');
    out.push('');
    out.push('Neither is simply \'better\': the right choice depends on what is being treated, '
      + 'the person\'s other conditions and medicines, and tolerance. Ask me about either one for '
      + 'the full detail.');
    return [out.join('\n'), []];
  }

  function composePopulation(question, hits, info) {
    const q = normalise(question), want = [];
    if (/pregnan|conceive|trimester/.test(q)) want.push('Pregnancy');
    if (/breastfeed|lactation|nursing|feeding/.test(q)) want.push('Breastfeeding');
    if (/child|kid|baby|infant|paediatric|pediatric/.test(q)) want.push('Paediatric dosage (label)');
    if (/kidney|renal|liver|hepatic|dialysis/.test(q)) want.push('Kidney / liver adjustment');
    if (!want.length) want.push('Warnings and precautions');
    const lines = [], used = [];
    const name = info.drugs.length ? BYSLUG.get(info.drugs[0]).name : '';
    hits.forEach((h, i) => {
      if (!want.includes(h.section)) return;
      for (const s of pickSentences(h.text, question, 3)) {
        lines.push(s.replace(/[.;]+$/, '') + '.' + cite(i + 1));
      }
      used.push(i + 1);
    });
    if (!lines.length) return [null, []];
    return ['**' + name + '** - ' + humanList(want.map(w => w.toLowerCase())) + ':\n\n'
      + lines.join('\n\n'), used];
  }

  /* =============================== engine ============================= */

  const DECLINE = {
    unknown_drug: n => 'That looks like a question about a specific medicine, but I could not '
      + 'match it to any of the ' + n + ' medicines in my dataset - so I am not going to answer '
      + 'it. Answering from anywhere other than the dataset is exactly how a medical chatbot ends '
      + 'up inventing a dose or a side effect.\n\nIf I have the medicine under a different name, '
      + 'try its generic name (for example paracetamol rather than a brand I may not list). You '
      + 'can also open the **Dataset** tab to see everything I cover.',
    low_confidence: n => 'I couldn\'t find anything in the pharmacy dataset that reliably answers '
      + 'that, so I\'m not going to guess - guessing is exactly what makes a medical chatbot '
      + 'dangerous.\n\nThe dataset covers ' + n + ' medicines. Try naming a medicine and what you '
      + 'want to know, for example "side effects of metformin", "amoxicillin dose for children", '
      + 'or "which medicine is used for typhoid".',
    out_of_scope: n => 'That\'s outside what this bot covers. I answer questions about the ' + n
      + ' medicines in the pharmacy dataset: what they treat, how they work, label doses, side '
      + 'effects, warnings, contraindications, interactions, use in pregnancy and breastfeeding, '
      + 'kidney and liver adjustment, storage, overdose and price.\n\nTry something like "what is '
      + 'azithromycin used for" or "which medicines treat hypertension".'
  };

  const SMALLTALK = n => 'Hello. I\'m PharmaBot - I answer questions about ' + n + ' medicines '
    + 'from a single curated pharmacy dataset, and I cite the exact section behind every '
    + 'answer.\n\nYou can ask me things like:\n'
    + '- What are the side effects of metformin?\n'
    + '- Which medicine is used for typhoid?\n'
    + '- Can I take ibuprofen with ramipril?\n'
    + '- Is azithromycin safe in pregnancy?\n'
    + '- Paracetamol vs ibuprofen\n'
    + '- How should insulin glargine be stored?\n\n'
    + 'I won\'t tell you what *you* personally should take - that needs a doctor or pharmacist.';

  function result(status, answer, hits, info, t0, extra) {
    const e = extra || {};
    return Object.assign({
      status, answer,
      intent: e.intent || null, reason: e.reason || null, gate: e.gate || null,
      confidence: e.confidence === undefined ? null : e.confidence,
      engine: e.engine || 'grounded composer',
      notes: e.notes || [], cited: e.cited || [],
      detected: {
        medicines: (info.drugs || []).map(s => BYSLUG.get(s).name),
        matched_as: info.matched_names || [],
        sections: info.sections || [],
        conditions: (info.conditions || []).slice(0, 5)
      },
      sources: hits.map((h, i) => ({
        n: i + 1, drug: h.drug, section: h.section, text: h.text, score: h.score,
        part: h.part + '/' + h.parts, slug: h.slug, drug_class: h.drug_class
      })),
      trace: e.trace || {},
      disclaimer: C.DISCLAIMER,
      latency_ms: Math.round(performance.now() - t0)
    });
  }

  function ask(question, opts) {
    const t0 = performance.now();
    const o = Object.assign({ k: C.TOP_K, minScore: C.MIN_SCORE }, opts || {});
    question = String(question || '').trim();
    const n = DRUGS.length;
    if (!question) return result('empty', 'Type a question to get started.', [], {}, t0);

    const [intent, info] = route(question);

    if (intent === I.SELF_HARM) {
      return result('refused', SAFETY.self_harm, [], info, t0,
        { intent, reason: 'self_harm', gate: 'safety' });
    }
    if (intent === I.EMERGENCY) {
      return result('refused', SAFETY.emergency, [], info, t0,
        { intent, reason: 'emergency', gate: 'safety' });
    }
    if (intent === I.PERSONAL) {
      return result('refused', SAFETY.personal, [], info, t0,
        { intent, reason: 'personal_advice', gate: 'safety' });
    }
    if (intent === I.SMALLTALK) {
      return result('answered', SMALLTALK(n), [], info, t0, { intent });
    }

    if (intent === I.DISEASE) {
      const [textOut] = composeDiseaseToDrug(question, info);
      if (textOut) {
        const [hits, trace] = search(question,
          { k: 4, sections: ['Uses (indications)', 'Conditions treated'] });
        return result('answered', textOut, hits, info, t0, { intent, trace, confidence: 0.95 });
      }
      const [hits, trace] = search(question,
        { k: 8, sections: ['Uses (indications)', 'Conditions treated'] });
      const conf = confidence(hits, question, false, true);
      const [t2, used] = composeDiseaseSearch(question, hits);
      if (t2 && conf >= Math.max(o.minScore, 0.45)) {
        return result('answered', t2, hits, info, t0, { intent, trace, confidence: conf, cited: used });
      }
      return result('declined', DECLINE.low_confidence(n), hits, info, t0,
        { intent, reason: 'low_confidence', trace, confidence: conf, gate: 'relevance' });
    }
    if (intent === I.INTERACTION && info.drugs.length) {
      const [textOut, used] = composeInteraction(question, info);
      const [hits, trace] = search(question,
        { k: o.k, drugSlugs: info.drugs, sections: ['Drug interactions'] });
      return result('answered', textOut, hits, info, t0,
        { intent, trace, confidence: 0.95, cited: used });
    }
    if (intent === I.COMPARISON && info.drugs.length >= 2) {
      const [textOut, used] = composeComparison(question, info);
      const [hits, trace] = search(question, { k: o.k, drugSlugs: info.drugs });
      return result('answered', textOut, hits, info, t0,
        { intent, trace, confidence: 0.95, cited: used });
    }

    let [hits, trace] = search(question,
      { k: o.k, drugSlugs: info.drugs, sections: info.sections, aliasHit: info.alias_hit });
    if (intent === I.UNKNOWN_DRUG) hits = [];
    const sectionFound = !!(info.sections || []).length
      && hits.some(h => (info.sections || []).includes(h.section));
    const conf = confidence(hits, question, !!info.drugs.length, sectionFound);

    if (intent === I.UNKNOWN_DRUG) {
      return result('declined', DECLINE.unknown_drug(n), hits, info, t0,
        { intent, reason: 'unknown_drug', trace, confidence: conf, gate: 'coverage' });
    }
    const gateAt = intent === I.OUT_OF_SCOPE ? Math.max(o.minScore, 0.5) : o.minScore;
    if (!hits.length || conf < gateAt) {
      const reason = intent === I.OUT_OF_SCOPE ? 'out_of_scope' : 'low_confidence';
      return result('declined', DECLINE[reason](n), hits, info, t0,
        { intent, reason, trace, confidence: conf, gate: 'relevance' });
    }

    let out, used;
    if (intent === I.POPULATION) {
      [out, used] = composePopulation(question, hits, info);
      if (!out) [out, used] = composeSectionLookup(question, hits, info);
    } else if (intent === I.IDENTIFY && info.drugs.length) {
      [out, used] = composeIdentify(question, hits, info);
    } else {
      [out, used] = composeSectionLookup(question, hits, info);
    }
    return result('answered', out, hits, info, t0,
      { intent, trace, confidence: conf, notes: notesFor(hits), cited: used });
  }

  /* ================================ load ============================== */

  async function load(onProgress) {
    const p = onProgress || (() => {});
    const t0 = performance.now();
    p('Loading the engine configuration', 5);
    CFG = await (await fetch('engine_config.json')).json();
    C = CFG.constants; T = CFG.text; R = CFG.router;
    for (const w of T.STOP) STOP.add(w);
    HINGLISH = T.HINGLISH;
    const synKeys = Object.keys(T.CONDITION_SYNONYMS).sort((a, b) => b.length - a.length);
    SYNONYM_RE = new RegExp('(?<![a-z])(' + synKeys.map(escapeRe).join('|') + ')(?![a-z])', 'g');
    SECTION_CUES = Object.entries(R.SECTION_CUES);
    for (const w of R.GENERIC_CONDITION_WORDS) GENERIC.add(w);
    for (const key of ['EMERGENCY_PATTERNS', 'SELF_HARM_PATTERNS', 'PERSONAL_PATTERNS',
      'UNKNOWN_DRUG_PATTERNS']) {
      PATTERNS[key] = R[key].map(s => new RegExp(s));
    }

    p('Loading the pharmacy dataset', 20);
    DRUGS = await (await fetch('drugs.json')).json();
    BYSLUG = new Map(DRUGS.map(d => [d.slug, d]));

    p('Loading the condition index', 45);
    DISEASE = await (await fetch('conditions.json')).json();

    p('Chunking ' + DRUGS.length + ' medicines into citable sections', 55);
    CHUNKS = buildChunks();
    BYSLUG_CHUNKS = new Map();
    CHUNKS.forEach((c, i) => {
      if (!BYSLUG_CHUNKS.has(c.slug)) BYSLUG_CHUNKS.set(c.slug, []);
      BYSLUG_CHUNKS.get(c.slug).push(i);
    });

    p('Building the BM25 index', 68);
    const texts = CHUNKS.map(c => c.index_text);
    BM25 = buildBM25(texts.map(t => tokens(t)));

    p('Building the character n-gram index', 82);
    await new Promise(r => setTimeout(r, 0));
    CHARIX = buildCharIndex(texts);

    p('Linking ' + DRUGS.length + ' medicines and their brand names', 95);
    ORDERED_NAMES = buildNameIndex();

    const words = DRUGS.reduce((a, d) =>
      a + Object.values(d.sections).reduce((x, t) => x + t.split(/\s+/).length, 0), 0);
    stats = {
      medicines: DRUGS.length, chunks: CHUNKS.length,
      sections: CFG.meta.sections_per_record.length,
      conditions: Object.keys(DISEASE).length,
      interaction_pairs: DRUGS.reduce((a, d) => a + d.interactions.length, 0),
      brands_india: DRUGS.reduce((a, d) => a + d.brand_names_india.length, 0),
      words,
      vocabulary_terms: BM25.terms, char_features: CHARIX.features,
      rankers: ['BM25', 'char-trigram tf-idf'],
      llm: 'off (grounded composer only)',
      load_seconds: Math.round((performance.now() - t0) / 10) / 100,
      provenance: CFG.meta.provenance
    };
    p('Ready', 100);
    return stats;
  }

  return {
    load, ask, route, normalise, tokens, findDrugs, findSections, findConditions,
    get stats() { return stats; },
    get drugs() {
      return DRUGS.slice().sort((a, b) => a.name.localeCompare(b.name)).map(d => ({
        slug: d.slug, name: d.name, drug_class: d.drug_class,
        brands: d.brand_names_india.slice(0, 4), rx: d.prescription_required,
        treats: d.treats.slice(0, 5)
      }));
    },
    get conditions() {
      return Object.entries(DISEASE).map(([k, v]) => ({ condition: k, count: v.length }))
        .sort((a, b) => b.count - a.count);
    },
    bySlug: s => BYSLUG.get(s),
    interactionsBetween(names) {
      const slugs = [], unknown = [];
      for (const nm of names) {
        const f = findDrugs(nm).drugs;
        if (f.length) slugs.push(f[0]); else unknown.push(nm);
      }
      const uniq = [...new Set(slugs)], pairs = [];
      for (let i = 0; i < uniq.length; i++) {
        for (let j = i + 1; j < uniq.length; j++) {
          const da = BYSLUG.get(uniq[i]), db = BYSLUG.get(uniq[j]);
          const recs = [];
          for (const rec of da.interactions) if (matchesDrug(rec.with, db)) recs.push(rec);
          for (const rec of db.interactions) if (matchesDrug(rec.with, da)) recs.push(rec);
          const seen = new Set(), findings = [];
          for (const r of recs) {
            const key = r.severity + '|' + r.effect.slice(0, 40);
            if (!seen.has(key)) { seen.add(key); findings.push(r); }
          }
          findings.sort((a, b) => (SEV_ORDER[a.severity] ?? 9) - (SEV_ORDER[b.severity] ?? 9));
          pairs.push({ a: da.name, b: db.name, findings });
        }
      }
      return { pairs, resolved: uniq.map(s => BYSLUG.get(s).name), unknown };
    }
  };
})();

if (typeof module !== 'undefined') module.exports = PB;
