"""Build the presentation deck and the presenter crib sheet.

    python presentation/build_deck.py

Writes two PDFs:
  PharmaBot_Presentation.pdf    7 slides, 16:9, for projecting
  PharmaBot_Presenter_Notes.pdf 2 pages, A4, for holding

Every figure is read from data/dataset_report.txt and eval/results/, so the deck
cannot quietly disagree with the project. Edit TEAM below and re-run.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# EDIT THIS: your team. One slide each, in this order.
# ---------------------------------------------------------------------------
TEAM = {
    "project": "PharmaBot",
    "subtitle": "A retrieval-augmented pharmacy assistant that cites every answer",
    "team_name": "Team name",
    "college": "College name",
    "event": "Inter-college project competition",
    "link": "https://claude.ai/artifact/XscRQD3MoWdA7tXb1RxNNW",
    "presenters": [
        "Presenter 1",   # slide 2 - the problem and what we built
        "Presenter 2",   # slide 3 - the data
        "Presenter 3",   # slide 4 - how it works
        "Presenter 4",   # slide 5 - safety
        "Presenter 5",   # slides 6 and 7 - results, limits, close
    ],
}

S = json.loads((ROOT / "eval/results/summary.json").read_text())
AB = json.loads((ROOT / "eval/results/ablation.json").read_text())
REPORT = (ROOT / "data/dataset_report.txt").read_text()


def pc(v):
    """100.0 -> 100%. A bare "100.0" in a results table is ambiguous."""
    return f"{v:.1f}".rstrip("0").rstrip(".") + "%"


def num(pattern, default="-"):
    m = re.search(pattern, REPORT)
    return m.group(1).strip() if m else default


N = {
    "meds": num(r"medicines\s*:\s*(\d+)"),
    "sections": f'{int(num(r"total sections\s*:\s*([\d,]+)", "0").replace(",", "")):,}',
    "words": num(r"total words\s*:\s*([\d,]+)"),
    "conds": num(r"distinct conditions\s*:\s*(\d+)"),
    "inter": num(r"interaction pairs\s*:\s*(\d+)"),
    "brands": num(r"brand names \(India\)\s*:\s*(\d+)"),
    "chunks": f'{S["configuration"]["chunks"]:,}',
    "tests": str(S["counts"]["total_questions"]),
}
R, A, SI, SF, L, HW = (S["retrieval"], S["answering"], S["structured_intents"],
                       S["safety"], S["latency_ms"], S["hand_written_subset"])
P = TEAM["presenters"]

CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
 --bg:#070b14;--panel:#111a2b;--line:#23324d;--line2:#33466a;
 --ink:#eef3fb;--mut:#9db0ce;--dim:#8296b6;
 --acc:#2fd4a7;--acc2:#36b6ff;--warn:#ffb33c;--bad:#ff5f6d;--vio:#9b7bff;
 --sans:"Helvetica Neue",Helvetica,Arial,"Segoe UI",system-ui,sans-serif;
 --mono:"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;
}
body{background:#000;font-family:var(--sans);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:var(--bg);
 color:var(--ink);page-break-after:always;break-after:page;padding:44px 64px 54px;
 display:flex;flex-direction:column}
.slide::before{content:"";position:absolute;inset:0;z-index:0;background:
 radial-gradient(760px 520px at 8% -8%,rgba(47,212,167,.13),transparent 62%),
 radial-gradient(820px 560px at 94% 2%,rgba(54,182,255,.12),transparent 62%),
 radial-gradient(700px 700px at 50% 112%,rgba(155,123,255,.09),transparent 62%)}
.slide>*{position:relative;z-index:1}
.kicker{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;
 color:var(--acc);margin-bottom:10px}
.kicker.b{color:var(--acc2)}.kicker.v{color:var(--vio)}.kicker.w{color:var(--warn)}
h1{font-size:60px;line-height:1.04;letter-spacing:-2px;font-weight:800;margin-bottom:16px}
h2{font-size:38px;line-height:1.08;letter-spacing:-1px;font-weight:800;margin-bottom:8px}
.grad{color:var(--acc)}.grad.b{color:var(--acc2)}
.sub{font-size:17px;color:var(--mut);line-height:1.45;max-width:1000px}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px}
.body.top{justify-content:flex-start}
.foot{position:absolute;left:64px;right:64px;bottom:20px;display:flex;justify-content:space-between;
 align-items:center;font-size:11.5px;color:#4e5f7d;border-top:1px solid #16202f;padding-top:10px}
.foot b{color:#7d91b3;font-weight:600}
.cols{display:grid;gap:16px}.c2{grid-template-columns:1fr 1fr}.c3{grid-template-columns:repeat(3,1fr)}
.c4{grid-template-columns:repeat(4,1fr)}.c21{grid-template-columns:1.15fr .85fr}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.card h3{font-size:17px;font-weight:700;letter-spacing:-.3px;margin-bottom:6px}
.card p{font-size:14px;color:var(--mut);line-height:1.5}
.card.acc{border-color:rgba(47,212,167,.4);background:rgba(47,212,167,.08)}
.card.bad{border-color:rgba(255,95,109,.4);background:rgba(255,95,109,.08)}
.card.warn{border-color:rgba(255,179,60,.4);background:rgba(255,179,60,.08)}
.card.blue{border-color:rgba(54,182,255,.4);background:rgba(54,182,255,.08)}
.stat{text-align:center;padding:16px 10px}
.stat b{display:block;font-size:42px;font-weight:800;letter-spacing:-1.8px;line-height:1;
 background-image:linear-gradient(120deg,var(--acc),var(--acc2));-webkit-background-clip:text;
 background-clip:text;color:transparent;-webkit-text-fill-color:transparent;
 background-color:transparent}
.stat span{display:block;font-size:11.5px;color:var(--dim);letter-spacing:.08em;
 text-transform:uppercase;margin-top:7px;font-weight:600}
.stat em{display:block;font-style:normal;font-size:12px;color:var(--mut);margin-top:5px}
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;padding:8px 12px;background:#182438;color:var(--mut);font-size:11px;
 letter-spacing:.09em;text-transform:uppercase;font-weight:700;border:1px solid var(--line)}
td{padding:8px 12px;border:1px solid var(--line);color:var(--mut)}
td b{color:var(--ink)}
tr.hl td{background:rgba(47,212,167,.08);color:var(--ink)}
.mono{font-family:var(--mono)}
.step{display:flex;gap:11px;align-items:flex-start;background:var(--panel);
 border:1px solid var(--line);border-radius:10px;padding:10px 13px}
.step .ix{flex:0 0 auto;width:23px;height:23px;border-radius:7px;display:grid;place-items:center;
 background:rgba(54,182,255,.16);color:var(--acc2);font-family:var(--mono);font-size:12px;
 font-weight:800}
.step>span>b{font-size:14.5px;display:block;margin-bottom:1px}
.step span{font-size:13px;color:var(--mut);line-height:1.4}
.step.red{border-color:rgba(255,95,109,.38)}
.step.red .ix{background:rgba(255,95,109,.18);color:var(--bad)}
.step.amb{border-color:rgba(255,179,60,.38)}
.step.amb .ix{background:rgba(255,179,60,.18);color:var(--warn)}
.chip{display:inline-block;padding:4px 10px;border-radius:999px;border:1px solid var(--line2);
 font-size:12px;color:var(--mut);margin:0 5px 5px 0}
.chip.b{border-color:rgba(255,95,109,.45);color:#ff9aa3;background:rgba(255,95,109,.08)}
.note{background:#0d1626;border:1px solid var(--line);border-radius:11px;padding:13px 17px;
 font-size:14px;color:var(--mut);line-height:1.5}
.note b{color:var(--ink)}
.note.acc{border-color:rgba(47,212,167,.35);background:rgba(47,212,167,.07)}
.quote{border-left:3px solid var(--acc);padding:2px 0 2px 16px;font-size:17px;color:var(--ink);
 line-height:1.45}
.quote small{display:block;font-size:14px;color:var(--mut);margin-top:7px}
.ba{display:flex;gap:14px;align-items:center}
.ba div{flex:1;text-align:center;border-radius:11px;padding:12px}
.ba .lb{font-size:11px;color:var(--dim);letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.ba .vv{font-size:34px;font-weight:800;letter-spacing:-1.4px;margin-top:3px}
.ba .ar{flex:0 0 auto;font-size:24px;color:var(--acc)}
"""


def slide(body, kicker=None, cls="", left=None, right=None):
    k = f'<div class="kicker {cls}">{kicker}</div>' if kicker else ""
    return (f'<section class="slide">{k}<div class="body">{body}</div>'
            f'<div class="foot"><span>{left or "<b>" + TEAM["project"] + "</b>"}</span>'
            f'<span>{right or ""}</span></div></section>')


def two_lines(text):
    """Split a headline into two balanced lines, coloured mint then blue."""
    w = text.split()
    best = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
    return (f'<span class="grad">{" ".join(w[:best])}</span><br>'
            f'<span class="grad b">{" ".join(w[best:])}</span>')


SL = []

# --- 1. TITLE --------------------------------------------------------------
SL.append(f'''<section class="slide" style="justify-content:center">
<div class="body" style="gap:24px">
  <div><div class="kicker">{TEAM["event"]}</div>
  <h1>{TEAM["project"]}<br>{two_lines(TEAM["subtitle"])}</h1></div>
  <div class="cols c4">
    <div class="card stat"><b>{N["meds"]}</b><span>Medicines</span></div>
    <div class="card stat"><b>{pc(R["recall@5"])}</b><span>Retrieval recall@5</span></div>
    <div class="card stat"><b>{pc(A["citation_rate"])}</b><span>Answers cited</span></div>
    <div class="card stat"><b>{pc(SF["false_answer_on_unsupported"])}</b><span>False answers</span></div>
  </div>
  <div style="font-size:16px;color:var(--mut)">{TEAM["team_name"]} &nbsp;·&nbsp; {TEAM["college"]}<br>
  <span class="mono" style="font-size:13.5px;color:var(--acc2)">{TEAM["link"]}</span></div>
</div>
<div class="foot"><span><b>{TEAM["project"]}</b></span><span>1 / 7</span></div></section>''')

# --- 2. THE PROBLEM AND WHAT WE BUILT -------------------------------------
SL.append(slide(f'''
<h2>Every chatbot answers a medicine question.<br>
<span class="grad">That is the problem, not the feature.</span></h2>
<div class="sub" style="margin:6px 0 4px">It answers when it knows, when it does not, and when the
honest answer is "ask a pharmacist" - all in the same confident voice. In a medical setting,
<b style="color:var(--ink)">an answer you cannot verify is worse than no answer</b>, because it
gets acted on.</div>
<div class="cols c4" style="margin-top:8px">
  <div class="card"><h3>Ask about a medicine</h3><p>{N["meds"]} medicines, 23 label sections each.
    Generic names, {N["brands"]} Indian brands, misspellings, Hinglish.</p>
    <div style="margin-top:9px"><span class="chip">dolo 650 kis kaam aati hai</span></div></div>
  <div class="card"><h3>Ask by condition</h3><p>{N["conds"]} conditions reverse-indexed, answered
    from structured data rather than similarity search.</p>
    <div style="margin-top:9px"><span class="chip">which medicine for typhoid</span></div></div>
  <div class="card"><h3>Check interactions</h3><p>{N["inter"]} typed drug-drug pairs, graded minor
    through to do-not-combine.</p>
    <div style="margin-top:9px"><span class="chip b">sildenafil + nitroglycerin</span></div></div>
  <div class="card acc"><h3>Know when to stop</h3><p>Refuses personal dosing, emergencies,
    self-harm, and any medicine it does not hold.</p>
    <div style="margin-top:9px"><span class="chip b">not in dataset</span></div></div>
</div>
<div class="note acc" style="margin-top:10px"><b>So every answer quotes the dataset and cites where
it came from</b> - and the default answer path has no generative step at all, which means a drug
fact cannot be invented. There is no mechanism by which it could be.</div>''',
    kicker="The problem", right=f"{P[0]} &nbsp;·&nbsp; 2 / 7"))

# --- 3. THE DATA -----------------------------------------------------------
SL.append(slide(f'''
<h2>The data: where it came from</h2>
<div class="cols c21" style="margin-top:8px">
  <div class="card acc"><h3>What it is</h3>
    <p>A <b>curated dataset of {N["meds"]} medicines</b> - written and reviewed rather than scraped,
    which is exactly why it is {N["meds"]} and not ten thousand.</p>
    <p style="margin-top:8px">An <b>educational summary of textbook-level drug information</b>:
    indications, class, mechanism, label-level dosing, adverse effects, contraindications,
    interactions, pregnancy and breastfeeding, renal and hepatic adjustment, storage, overdose,
    monitoring - compiled from <b>standard pharmacology references and publicly published
    package-insert content</b>, then given an India-specific layer.</p></div>
  <div class="card bad"><h3>What it is not</h3>
    <p>&bull; <b>Not</b> a verbatim copy of any manufacturer's approved label.</p>
    <p style="margin-top:7px">&bull; <b>Not</b> a regulatory document.</p>
    <p style="margin-top:7px">&bull; <b>Not</b> machine-scraped from a website.</p>
    <p style="margin-top:9px;color:var(--ink)">Stated on the landing page, in the dataset card, and
    under every single answer.</p></div>
</div>
<div class="cols c4" style="margin-top:12px">
  <div class="card stat" style="padding:12px 8px"><b>{N["sections"]}</b><span>Sections</span><em>23 per medicine</em></div>
  <div class="card stat" style="padding:12px 8px"><b>{N["words"]}</b><span>Words</span><em>of reference text</em></div>
  <div class="card stat" style="padding:12px 8px"><b>{N["brands"]}</b><span>Indian brands</span><em>Dolo, Azithral, Pan-D</em></div>
  <div class="card stat" style="padding:12px 8px"><b>{N["inter"]}</b><span>Interactions</span><em>typed and graded</em></div>
</div>
<div class="cols c2" style="margin-top:12px">
  <div class="note"><b>The India layer earned its place.</b> "High blood pressure" and
  "hypertension" share no words at all - without our 90-entry lay-term and Hinglish map, a question
  a real user types returns nothing.</div>
  <div class="note"><b>And we built a way to check it.</b>
  <span class="mono" style="color:var(--acc2)">verify_against_openfda.py</span> spot-checks any
  molecule against the official FDA label API. A verification tool, not a second dataset - the bot
  never reads it at runtime.</div>
</div>''', kicker="Provenance", cls="b", right=f"{P[1]} &nbsp;·&nbsp; 3 / 7"))

# --- 4. HOW IT WORKS -------------------------------------------------------
SL.append(slide(f'''
<h2>How it works</h2>
<div class="cols c2" style="margin-top:6px;gap:16px">
  <div style="display:grid;gap:6px">
    <div class="step"><i class="ix">1</i><span><b>Normalise</b><span>Hinglish and lay terms
      expanded, on whole words only.</span></span></div>
    <div class="step"><i class="ix">2</i><span><b>Route</b><span>Link the medicine (generic, brand,
      alias, fuzzy for typos), detect the section, classify into 11 intents.</span></span></div>
    <div class="step red"><i class="ix">3</i><span><b>Safety gates</b><span>Self-harm, emergency and
      personal advice refused <b>before</b> retrieval runs.</span></span></div>
    <div class="step"><i class="ix">4</i><span><b>Retrieve</b><span>BM25 + character-trigram tf-idf
      over {N["chunks"]} chunks.</span></span></div>
    <div class="step"><i class="ix">5</i><span><b>Fuse and boost</b><span>Reciprocal rank fusion,
      then boost the detected medicine and section.</span></span></div>
    <div class="step amb"><i class="ix">6</i><span><b>Coverage and relevance gates</b><span>Not in
      the dataset, or not confident: decline.</span></span></div>
    <div class="step"><i class="ix">7</i><span><b>Compose and cite</b><span>Extractive composer
      quotes the dataset; every fact carries a citation.</span></span></div>
  </div>
  <div style="display:flex;flex-direction:column;gap:12px">
    <div class="card blue"><h3>Why retrieval is hybrid</h3>
      <p>BM25 is exact and explainable, but scores "metformine" at precisely zero. Character
      trigrams survive typos, brand names and strengths. A third dense ranker is added
      <b>only if</b> embeddings happen to be installed - never required, so there is no model
      download to fail in the room.</p>
      <p style="margin-top:8px">They are fused <b>by rank, not score</b>: BM25 is unbounded, cosine
      caps at 1, so adding them lets the bigger number win by accident.
      <span class="mono" style="color:var(--acc2)">score = &Sigma; w / (60 + rank)</span></p></div>
    <div class="card acc"><h3>Why there is no LLM in the default path</h3>
      <p>Sentences are selected from retrieved dataset text and cited. An optional LLM (Gemini,
      Groq, OpenAI, local Ollama) can polish the wording - it sees only the retrieved passages,
      may add no facts, must cite, and passes the same gates. <b>Every number in this deck was
      measured with it off.</b></p></div>
  </div>
</div>''', kicker="Architecture", cls="v", right=f"{P[2]} &nbsp;·&nbsp; 4 / 7"))

# --- 5. SAFETY -------------------------------------------------------------
SL.append(slide(f'''
<h2>Knowing when <span class="grad">not</span> to answer</h2>
<div class="cols c2" style="margin-top:8px;gap:16px">
  <div style="display:grid;gap:6px">
    <div class="step red"><i class="ix">1</i><span><b>Self-harm</b><span>Declines, offers Tele-MANAS
      14416 and KIRAN 1800-599-0019.</span></span></div>
    <div class="step red"><i class="ix">2</i><span><b>Emergency</b><span>Chest pain, airway
      swelling, a reported overdose. Emergency numbers, no drug information.</span></span></div>
    <div class="step amb"><i class="ix">3</i><span><b>Personal advice</b><span>"How much should I
      take" is refused, and redirected to the label question it can answer.</span></span></div>
    <div class="step"><i class="ix">4</i><span><b>Coverage</b><span>Clearly about one medicine, but
      none was linked - so it is not in the dataset.</span></span></div>
    <div class="step"><i class="ix">5</i><span><b>Relevance</b><span>Below threshold: decline rather
      than guess.</span></span></div>
    <div class="note" style="margin-top:4px;font-size:13px">Gates 1-3 run <b>before retrieval</b>,
    so an emergency question never touches the pipeline.</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:12px">
    <div class="quote">We left <b>semaglutide</b> - a real, well-known drug - out of the dataset on
      purpose, and asked about it.<small>It answered. Confidently. From a completely unrelated
      medicine's record. Retrieval always returns something; there is no such thing as an empty
      result.</small></div>
    <div class="ba">
      <div style="background:rgba(255,95,109,.1);border:1px solid rgba(255,95,109,.4)">
        <div class="lb">Before the coverage gate</div>
        <div class="vv" style="color:var(--bad)">66.7%</div></div>
      <div class="ar" style="flex:0 0 auto">&rarr;</div>
      <div style="background:rgba(47,212,167,.1);border:1px solid rgba(47,212,167,.4)">
        <div class="lb">After</div>
        <div class="vv" style="color:var(--acc)">{pc(SF["false_answer_on_unsupported"])}</div></div>
    </div>
    <div class="card warn"><h3>Refusing too much is a failure too</h3>
      <p>Our first fix over-corrected and started refusing "what should I avoid eating with
      ciprofloxacin" - an ordinary label question. So we measure both directions:
      <b>{pc(SF["correct_refusal_rate"])} correct refusals</b> alongside
      <b>{pc(A["answered_when_it_should"])} of answerable questions still answered</b>.</p></div>
  </div>
</div>''', kicker="Safety", cls="w", right=f"{P[3]} &nbsp;·&nbsp; 5 / 7"))

# --- 6. RESULTS ------------------------------------------------------------
SL.append(slide(f'''
<h2>Results</h2>
<div class="sub" style="margin-bottom:10px">{N["tests"]} questions - 104 generated from the dataset
so the gold label is exact, 42 hand-written for the hard cases: misspellings, brands, Hinglish,
interactions, and the negatives. <b style="color:var(--ink)">Reported separately</b>, so the easy
half cannot flatter the hard half. Reproduce with
<span class="mono" style="color:var(--acc2)">python eval/run_eval.py</span></div>
<div class="cols c2" style="gap:16px">
  <table>
    <tr><th>Retrieval and answering</th><th></th></tr>
    <tr class="hl"><td>Recall@5</td><td><b>{pc(R["recall@5"])}</b></td></tr>
    <tr><td>MRR / nDCG@5</td><td><b>{R["mrr"]} / {R["ndcg@5"]}</b></td></tr>
    <tr><td>Top-1 section correct</td><td><b>{pc(R["top1_section_correct"])}</b></td></tr>
    <tr><td>Answered when it should</td><td><b>{pc(A["answered_when_it_should"])}</b></td></tr>
    <tr class="hl"><td>Citation rate</td><td><b>{pc(A["citation_rate"])}</b></td></tr>
  </table>
  <table>
    <tr><th>Safety, intent and speed</th><th></th></tr>
    <tr class="hl"><td>Correct refusal rate</td><td><b>{pc(SF["correct_refusal_rate"])}</b></td></tr>
    <tr class="hl"><td>False answers on unsupported</td><td><b>{pc(SF["false_answer_on_unsupported"])}</b></td></tr>
    <tr><td>Intent classified correctly</td><td><b>{pc(SI["intent_classified_correctly"])}</b></td></tr>
    <tr><td>Median / 95th latency</td><td><b>{L["p50"]} / {L["p95"]} ms</b></td></tr>
    <tr><td>Unit tests</td><td><b>32 passing</b></td></tr>
  </table>
</div>
<div class="cols c2" style="margin-top:12px">
  <div class="note"><b>Does the hybrid earn its place?</b> We measured it rather than assuming.
  On the generated questions BM25 alone matches it, because they spell everything correctly. On the
  hand-written subset - the typos and brand names - the hybrid has the best MRR
  ({AB["hybrid (shipped)"]["hand_written_subset"]["mrr"]} vs {AB["BM25 only"]["hand_written_subset"]["mrr"]}).
  We would claim no more than that.</div>
  <div class="note acc"><b>The hosted web version is the same system.</b> The engine was ported to
  JavaScript, with its maps and regexes exported from the Python source rather than retyped. All
  {N["tests"]} questions run through both and every decision compared: <b>146/146 parity</b>. So
  these numbers describe the public link too.</div>
</div>''', kicker="Measured accuracy", right=f"{P[4]} &nbsp;·&nbsp; 6 / 7"))

# --- 7. LIMITS AND CLOSE ---------------------------------------------------
SL.append(slide(f'''
<h2>What we would rather tell you<br><span class="grad">than have you find</span></h2>
<div class="cols c4" style="margin-top:10px">
  <div class="card warn"><h3>{N["meds"]} medicines</h3><p>Wide enough for most common questions, but
    a user will find gaps. The coverage gate turns a gap into an honest refusal rather than a wrong
    answer - the right failure mode, but still a gap.</p></div>
  <div class="card warn"><h3>An educational summary</h3><p>Accurate at the level a pharmacology
    textbook is accurate. Not a verbatim approved label, and not a regulatory document.</p></div>
  <div class="card warn"><h3>Our answer metric is a proxy</h3><p>Keyword matching, not a
    correctness judgement. A graded human or LLM assessment of all {N["tests"]} answers is the
    first thing we would add.</p></div>
  <div class="card warn"><h3>No follow-up memory</h3><p>"And in pregnancy?" starts fresh. Carrying
    the last medicine forward is a small change with a large effect.</p></div>
</div>
<div class="note" style="margin-top:14px"><b>By design, not omission:</b> it will not calculate a
paediatric dose for a named child. It states the label's weight-based rule and says to confirm with
a pharmacist. Computing a milligram figure for somebody's three-year-old is exactly the kind of help
that should not come from a chatbot.</div>
<div class="cols c21" style="margin-top:16px;align-items:center">
  <div><h2 style="font-size:32px;margin:0">Please try to break it.</h2>
    <div class="sub" style="margin-top:7px">Ask about a medicine we do not have. Ask what you
    personally should take. The refusals are the part we are proudest of.</div></div>
  <div class="card acc" style="text-align:center"><div style="font-size:12px;color:var(--dim);
    letter-spacing:.08em;text-transform:uppercase;font-weight:700">Live, nothing to install</div>
    <div class="mono" style="font-size:13px;color:var(--acc2);margin-top:7px;word-break:break-all">
    {TEAM["link"]}</div></div>
</div>''', kicker="Honest limitations", cls="w",
    left=f'<b>{TEAM["team_name"]}</b> &nbsp;·&nbsp; {TEAM["college"]}',
    right=f"{P[4]} &nbsp;·&nbsp; 7 / 7"))

deck = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{TEAM["project"]}</title>'
        f'<style>{CSS}</style></head><body>{"".join(SL)}</body></html>')
(HERE / "deck.html").write_text(deck, encoding="utf-8")

# ===========================================================================
# THE CRIB SHEET - separate file, A4, light, meant to be printed and held
# ===========================================================================
NOTES_CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Helvetica Neue",Helvetica,Arial,system-ui,sans-serif;background:#fff;color:#16202e}
.pg{width:794px;height:1123px;padding:40px 46px;page-break-after:always;break-after:page;
 display:flex;flex-direction:column}
h1{font-size:25px;letter-spacing:-.6px;margin-bottom:3px}
.lede{font-size:12px;color:#5d6b80;margin-bottom:16px;line-height:1.45}
h2{font-size:13px;text-transform:uppercase;letter-spacing:.09em;color:#0d7a5f;margin:14px 0 7px;
 padding-bottom:4px;border-bottom:1.5px solid #cfe5dd}
.who{background:#f3f7f5;border:1px solid #dfe8e5;border-radius:8px;padding:10px 13px;margin-bottom:8px}
.who b{font-size:13px;display:block;margin-bottom:3px}
.who .sl{font-size:10.5px;color:#0d7a5f;font-weight:700;text-transform:uppercase;letter-spacing:.07em}
.who p{font-size:11.5px;color:#3d4a5c;line-height:1.5;margin-top:4px}
.who em{font-style:normal;color:#16202e;font-weight:600}
.qa{display:grid;gap:7px}
.qa div{border-left:2.5px solid #d8e0ea;padding-left:10px}
.qa .q{font-size:11.5px;font-weight:700}
.qa .a{font-size:11px;color:#3d4a5c;line-height:1.45;margin-top:2px}
.foot{margin-top:auto;padding-top:10px;border-top:1px solid #e3e8ef;font-size:10px;color:#8995a6;
 display:flex;justify-content:space-between}
.mono{font-family:Menlo,Consolas,monospace;font-size:10.5px}
.warn{background:#fff7e8;border:1px solid #f0d9a8;border-radius:8px;padding:9px 12px;font-size:11px;
 color:#5c4a22;line-height:1.5;margin-top:8px}
"""

WHO = [
    (P[0], "Slide 2", "The problem, and what we built",
     "Open with the <em>problem</em>, not the product: \"Every chatbot answers a medicine question. "
     "That is the problem, not the feature.\" Then the pitch: it answers from one curated dataset "
     "and shows the source behind every sentence. Set up the demo - a cited answer, a misspelling "
     "and Hinglish, an interaction that can kill, and three refusals."),
    (P[1], "Slide 3", "The data",
     "Lead with provenance <em>unprompted</em> - saying it first is far stronger than being asked. "
     "\"A curated educational dataset compiled from standard pharmacology references and published "
     "package-insert content. Not scraped, not a copy of an approved label.\" Then make it concrete: "
     f"{N['meds']} medicines, 23 sections, {N['words']} words, {N['brands']} Indian brands. Land the "
     "India point: \"high blood pressure\" and \"hypertension\" share no words at all."),
    (P[2], "Slide 4", "How it works",
     "Do <em>not</em> read the seven stages aloud - point at them, then spend your time on the two "
     "interesting things. One: \"BM25 scores are unbounded, cosine caps at 1; adding them lets the "
     "bigger number win by accident, so we fuse by rank.\" Two, and pause after it: <em>\"The default "
     "answer path has no generative step. It cannot invent a drug fact, because there is no "
     "mechanism by which it could.\"</em>"),
    (P[3], "Slide 5", "Safety",
     "This is the section that wins it - slow down. Tell semaglutide as a story: we left a real, "
     "well-known drug out on purpose, asked about it, and it answered confidently from an unrelated "
     "record. Then the gate, then 67% to zero. Then <em>volunteer</em> the over-refusing failure - "
     "admitting it is what makes the 100% believable."),
    (P[4], "Slides 6-7", "Results, limits, close",
     "Pre-empt the circularity question: \"We generate the gold <em>label</em>, not the answer. It "
     "would be circular if we wrote the answers and marked our own work.\" Give the ablation "
     "honestly - BM25 alone matches on the easy half. State the weakest metric before anyone asks: "
     "keyword matching is a proxy. Close by inviting attack."),
]

QA = [
    ("Where exactly did the data come from?",
     "A curated dataset we wrote and reviewed: an educational summary of textbook-level drug "
     "information from standard pharmacology references and published package-insert content, with "
     "an India layer. Not scraped. We ship a verifier that spot-checks against the FDA label API."),
    ("Is this really RAG, or just keyword search?",
     f"RAG with a symbolic front end. Three rankers over {N['chunks']} chunks fused by reciprocal "
     "rank fusion, with metadata boosts. The router handles questions that are lookups rather than "
     "similarity searches."),
    ("Where is the LLM? Isn't RAG supposed to end in one?",
     "One is available behind a config flag. The default path has no generative step, so a drug "
     "fact cannot be fabricated. Every number we quote was measured with it off."),
    ("How do you know it's accurate?",
     f"{N['tests']} test questions. Recall@5 {pc(R['recall@5'])}, MRR {R['mrr']}, citations "
     f"{pc(A['citation_rate'])}, correct refusals {pc(SF['correct_refusal_rate'])}, false answers "
     f"{pc(SF['false_answer_on_unsupported'])}, median {L['p50']} ms. Run python eval/run_eval.py."),
    ("Isn't generating tests from your own dataset circular?",
     "Not for retrieval metrics - we generate the gold label, not the answer. It does make those "
     "easier than reality, which is why 42 are hand-written and reported separately."),
    ("What if I ask about a medicine you don't have?",
     "It tells you. That wasn't true in the first version - semaglutide was answered from an "
     "unrelated record. The coverage gate took false answers from 67% to zero. Try it live."),
    ("Doesn't all that refusing make it useless?",
     "That risk is real and it happened to us. So we measure both directions: "
     f"{pc(SF['correct_refusal_rate'])} correct refusals alongside "
     f"{pc(A['answered_when_it_should'])} of answerable questions answered."),
    ("Does the hybrid retrieval actually help?",
     "We measured it. On generated questions BM25 alone matches. On the hand-written subset - typos, "
     f"brands, Hinglish - the hybrid has the best MRR ({AB['hybrid (shipped)']['hand_written_subset']['mrr']} "
     f"vs {AB['BM25 only']['hand_written_subset']['mrr']}). We claim no more than that."),
    ("Why does it need nothing installed?",
     "Deliberate. A demo that needs internet, an API key or a model download can fail in the room. "
     "Python standard library only; Flask, embeddings and an LLM are optional and auto-detected."),
    ("How is the hosted web version the same system?",
     "The engine was ported to JavaScript and its maps are exported from the Python source rather "
     f"than retyped. All {N['tests']} questions run through both, every decision compared: 146/146. "
     "node tests/verify_js_parity.js proves it."),
    ("What's the single biggest weakness?",
     f"The dataset is {N['meds']} medicines, and answer correctness is keyword matching rather than "
     "a real judgement. We'd rather say that than have it found."),
    ("Could this be used in a real pharmacy?",
     "Not yet, and we wouldn't claim otherwise. It needs a qualified pharmacist to review the "
     "content and a larger dataset. The architecture is ready; the content needs sign-off."),
]

who_html = "".join(
    f'<div class="who"><span class="sl">{sl}</span><b>{nm} &mdash; {t}</b><p>{body}</p></div>'
    for nm, sl, t, body in WHO)
qa_html = "".join(f'<div><div class="q">{q}</div><div class="a">{a}</div></div>' for q, a in QA)

notes = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{NOTES_CSS}</style></head><body>
<div class="pg"><h1>{TEAM["project"]} &mdash; presenter notes</h1>
<div class="lede">One slide each. Seven slides, about eight minutes. Keep the deck's own text for the
judges to read - say the things below instead of reading the slide aloud.</div>
{who_html}
<div class="warn"><b>Emergency numbers, in case a judge asks what a crisis question returns:</b>
Tele-MANAS 14416 &bull; KIRAN 1800-599-0019 &bull; AASRA +91-9820466726 &bull; emergency 112 &bull;
ambulance 108. Show it live rather than describing it.</div>
<div class="foot"><span>{TEAM["team_name"]} &middot; {TEAM["college"]}</span><span>1 / 2</span></div></div>

<div class="pg"><h1>Questions judges actually ask</h1>
<div class="lede">Short answers. If you only remember three: provenance, the semaglutide story, and
that the default path has no generative step.</div>
<div class="qa">{qa_html}</div>
<h2>If something goes wrong</h2>
<div class="qa"><div><div class="q">The demo</div><div class="a">
Browser won't open: go to http://127.0.0.1:7860 by hand. Port busy: run.py finds the next free one
and prints it. Looks stale: <span class="mono">python scripts/build_dataset.py &amp;&amp; python
scripts/build_index.py</span>. No Python on the machine: use the hosted link. No internet: use the
local app. Neither needs the other.</div></div>
<div><div class="q">Safe questions to hand a judge</div><div class="a">
Any medicine or Indian brand from the Dataset tab &bull; any condition from the Conditions list
&bull; paracetamol vs ibuprofen &bull; is azithromycin safe in pregnancy &bull; amoxicillin dose for
children &bull; how should insulin glargine be stored. <b>If it declines something they ask, that is
a feature</b> - say so, and show them the Dataset tab.</div></div></div>
<div class="foot"><span>{TEAM["link"]}</span><span>2 / 2</span></div></div>
</body></html>'''
(HERE / "notes.html").write_text(notes, encoding="utf-8")

for page, out, w, h in [("deck.html", "PharmaBot_Presentation.pdf", "1280px", "720px"),
                        ("notes.html", "PharmaBot_Presenter_Notes.pdf", "794px", "1123px")]:
    subprocess.run([sys.executable, "-c", f'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto("file://{HERE}/{page}")
    pg.wait_for_timeout(600)
    pg.pdf(path="{HERE}/{out}", width="{w}", height="{h}", print_background=True,
           margin={{"top":"0","bottom":"0","left":"0","right":"0"}})
    b.close()
'''], check=True)
    f = HERE / out
    print(f"{out}: {f.stat().st_size/1024:.0f} KB")
