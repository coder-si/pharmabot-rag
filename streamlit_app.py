"""PharmaBot - Streamlit interface.

    streamlit run streamlit_app.py

On Streamlit Community Cloud, set the main file to streamlit_app.py. LLM keys go
in the app's Secrets (Settings -> Secrets), for example:

    LLM_PROVIDER = "groq"
    GROQ_API_KEY = "gsk_..."

Without a key the app runs on the grounded composer, with the same retrieval,
citations and refusals.
"""
import json
import os
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent

st.set_page_config(page_title="PharmaBot - cited medicine answers", page_icon="💊",
                   layout="wide", initial_sidebar_state="collapsed")

# Secrets -> environment, before pharmabot.config is imported.
try:
    for key in ("LLM_PROVIDER", "LLM_MODEL", "GEMINI_API_KEY", "GROQ_API_KEY",
                "OPENAI_API_KEY", "OPENAI_BASE_URL", "PHARMABOT_EMBED", "PROMPT_VERSION"):
        if key in st.secrets and not os.environ.get(key):
            os.environ[key] = str(st.secrets[key])
except Exception:
    pass  # no secrets file: fine

from pharmabot import config  # noqa: E402
from pharmabot.engine import PharmaBot  # noqa: E402

# Visual style follows the "AI Chatbot UI" Figma community template (Nivaaz
# Sehmbhi): a white card on a soft pink-lavender glow, a sparkle mark over
# "Ask ... anything", small ME / AI labels above light bubbles, suggestion
# chips above a rounded input, and an animated loading indicator.
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stMarkdown, .stButton button, input, textarea {
  font-family: 'Manrope', system-ui, sans-serif !important;}
.stApp {
  background:
    radial-gradient(ellipse 45% 40% at 30% 85%, rgba(240,190,235,.55), transparent 70%),
    radial-gradient(ellipse 45% 45% at 70% 70%, rgba(196,190,250,.55), transparent 70%),
    radial-gradient(ellipse 60% 50% at 50% 100%, rgba(250,215,240,.6), transparent 75%),
    #fdfbfe;
  background-attachment: fixed;}
.block-container {padding-top: 1.2rem; max-width: 980px;}
header[data-testid="stHeader"] {background: transparent;}
section[data-testid="stSidebar"] {background: rgba(255,255,255,.75); backdrop-filter: blur(10px);
  border-right: 1px solid rgba(180,170,220,.25);}

/* hero */
.pb-hero {text-align:center; margin: 1.6rem 0 .6rem 0;}
.pb-spark {font-size: 1.9rem; line-height: 1; color:#1c1726;}
.pb-title {font-size: 1.55rem; font-weight: 500; color:#1c1726; margin:.55rem 0 .15rem 0;}
.pb-sub {color:#8a8298; font-size:.9rem; margin:0;}

/* tabs: quiet pills (react-aria markup in Streamlit >= 1.50, baseweb before) */
[role="tablist"] {gap:.4rem; justify-content:center; border-bottom:none !important;
  box-shadow:none !important;}
[role="tablist"]::after, [role="tablist"]::before {display:none !important;}
[role="tab"] {background: rgba(255,255,255,.75) !important; border:1px solid #ece6f5 !important;
  border-radius:999px !important; padding:.3rem 1rem !important; height:auto !important;
  color:#5b5368 !important; box-shadow:none !important;}
[role="tab"] p {font-size:.84rem !important;}
[role="tab"][aria-selected="true"] {background:#1c1726 !important; border-color:#1c1726 !important;}
[role="tab"][aria-selected="true"] p {color:#fff !important;}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"] {display:none;}

[data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] {background: transparent !important;}
[data-testid="stBottomBlockContainer"] {max-width: 980px; padding-left: 5rem; padding-right: 5rem;}

/* segmented navigation styled as the template's pills */
[data-testid="stButtonGroup"] {justify-content:center; display:flex;}
[data-testid="stButtonGroup"] > div {justify-content:center; gap:.4rem; flex-wrap:wrap;}
[data-testid="stButtonGroup"] button {border-radius:999px !important; border:1px solid #ece6f5 !important;
  background:rgba(255,255,255,.75) !important; color:#5b5368 !important; padding:.25rem 1rem !important;
  min-height:0 !important;}
[data-testid="stButtonGroup"] button[kind$="Active"], [data-testid="stButtonGroup"] button[aria-checked="true"] {
  background:#1c1726 !important; color:#fff !important; border-color:#1c1726 !important;}
[data-testid="stButtonGroup"] button p {font-size:.84rem !important;}

/* chat labels and bubbles */
.pb-label {font-size:.66rem; letter-spacing:.08em; color:#9a92a8; margin:.9rem 0 .2rem .15rem;
  text-transform:uppercase; font-weight:600;}
.pb-label-ai {margin-left: 3.2rem;}
.pb-me {display:inline-block; background:#fff; border:1px solid #eee8f4; border-radius:12px;
  padding:.45rem .8rem; font-size:.92rem; color:#1c1726; box-shadow:0 1px 2px rgba(60,40,90,.04);}
[class*="st-key-ai_"] {margin-left: 3rem; width: calc(100% - 3rem) !important; background: rgba(244,240,253,.92);
  border:1px solid #e6def8; border-radius:14px; padding: .75rem 1rem .55rem 1rem;
  box-shadow: 0 6px 24px rgba(120,90,200,.07);}
[class*="st-key-ai_"] p, [class*="st-key-ai_"] li {font-size:.92rem; color:#231d2e;}

/* chips */
.pb-chip {display:inline-block; font-size:.68rem; font-weight:600; padding:.1rem .5rem;
  border-radius:999px; margin:.15rem .25rem .1rem 0; border:1px solid #e4ddf0; color:#6b6378;
  background:rgba(255,255,255,.8);}
.pb-ok {background:#e9f9ef; color:#17663a; border-color:#bfe9cf;}
.pb-warn {background:#fff6e3; color:#8a5a00; border-color:#f6dc9f;}
.pb-stop {background:#fdecec; color:#9b1c1c; border-color:#f5c2c2;}

/* sources */
.pb-src {background:#fff; border:1px solid #ece6f5; border-radius:12px; padding:.55rem .75rem;
  margin:.35rem 0; font-size:.84rem; color:#3b3448;}
.pb-src b {color:#6d4fd8;}
.pb-store b {color:#c2417d;}

/* suggestions + input */
.pb-suggest {font-size:.72rem; color:#8a8298; margin:.4rem 0 .3rem .1rem;}
[class*="st-key-sug_"] button {background:#f5f2fb; border:1px solid #ebe5f6; color:#3b3448;
  border-radius:10px; font-size:.8rem; padding:.35rem .6rem; min-height:0; text-align:left;
  justify-content:flex-start;}
[class*="st-key-sug_"] button:hover {border-color:#b9a8ef; color:#1c1726; background:#efe9fb;}
[data-testid="stChatInput"] {border-radius:12px !important; border:1px solid #d9d2e6 !important;
  background:#fff !important; box-shadow:0 4px 20px rgba(120,90,200,.08);}
[data-testid="stChatInput"] textarea {font-size:.9rem;}
[data-testid="stChatInputSubmitButton"] {background: transparent !important; color:#8f88a0 !important;}

/* loading animation: three pulsing dots + shimmering line */
.pb-loading {margin-left:3rem; display:flex; align-items:center; gap:.7rem;
  background:rgba(244,240,253,.92); border:1px solid #e6def8; border-radius:14px;
  padding:.7rem 1rem; width: fit-content;}
.pb-dots span {display:inline-block; width:7px; height:7px; margin:0 2px; border-radius:50%;
  background:#8b6cf0; animation: pb-bounce 1.2s infinite ease-in-out both;}
.pb-dots span:nth-child(2){animation-delay:.15s; background:#b07ee8;}
.pb-dots span:nth-child(3){animation-delay:.3s; background:#e08bd6;}
@keyframes pb-bounce {0%,80%,100%{transform:scale(.55);opacity:.45} 40%{transform:scale(1);opacity:1}}
.pb-shimmer {font-size:.8rem; color:#8a8298; background: linear-gradient(90deg,#8a8298 0%,#cbbcf5 50%,#8a8298 100%);
  background-size:200% 100%; -webkit-background-clip:text; background-clip:text; color:transparent;
  animation: pb-shine 1.6s linear infinite;}
@keyframes pb-shine {from{background-position:200% 0} to{background-position:-200% 0}}

/* severity colours */
.pb-sev-contraindicated, .pb-sev-major {color:#b91c1c; font-weight:700;}
.pb-sev-moderate {color:#b45309; font-weight:700;}
.pb-sev-minor {color:#15803d; font-weight:700;}
.pb-boot .pb-loading {margin: 0 auto; max-width: 560px;}
.pb-foot {color:#9a92a8; font-size:.72rem; text-align:center; margin-top:.8rem;}
div[data-testid="stMetric"] {background:rgba(255,255,255,.8); border:1px solid #ece6f5;
  border-radius:12px; padding:.6rem .8rem;}
</style>
"""
LOADING = ("<div class='pb-loading'><span class='pb-dots'><span></span><span></span><span></span>"
           "</span><span class='pb-shimmer'>{msg}</span></div>")
st.markdown(CSS, unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def load_bot():
    return PharmaBot()


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None


# ---------------------------------------------------------------- loading state
if "bot" not in st.session_state:
    boot = st.empty()
    boot.markdown("<div style='height:30vh'></div><div class='pb-boot'>" + LOADING.format(
        msg="Loading the medicine dataset, the embedding model and the FAISS index. "
            "The very first start on a new server also downloads all-MiniLM-L6-v2 "
            "(about a minute).") + "</div>",
        unsafe_allow_html=True)
    try:
        st.session_state.bot = load_bot()
        boot.empty()
    except Exception as e:  # error state
        boot.empty()
        st.error(f"The engine failed to load: {type(e).__name__}: {e}")
        st.info("If the dataset files are missing, run `python scripts/build_index.py` "
                "and redeploy.")
        st.stop()

bot = st.session_state.bot
stats = bot.stats()
vs = stats.get("vector_store") or {}

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("### Engine")
    st.markdown(
        f"<span class='pb-chip pb-ok'>{stats['medicines']} medicines</span>"
        f"<span class='pb-chip'>{stats['chunks']:,} chunks</span>"
        f"<span class='pb-chip'>{stats['store_products']} store products</span>",
        unsafe_allow_html=True)
    st.caption("Retrieval")
    for r in stats["rankers"]:
        st.markdown(f"- {r}")
    if vs:
        st.caption(f"Embeddings: **{vs['model']}**, {vs['dim']} dimensions, "
                   f"{vs['vectors']:,} vectors in {vs['store']} (cosine).")
    for note in stats.get("dense_notes") or []:
        st.caption(f"ℹ️ {note}")
    llm_on = bot.llm_ready
    st.caption("Generation")
    st.markdown(f"- {'LLM: ' + config.LLM_PROVIDER + ' + grounding check' if llm_on else 'Grounded composer (no LLM key set)'}")

    st.markdown("### Settings")
    top_k = st.slider("Passages retrieved (top-k)", 3, 10, config.TOP_K,
                      help="How many chunks are passed to the answer step and shown as sources.")
    min_score = st.slider("Confidence gate", 0.05, 0.6, float(config.MIN_SCORE), 0.01,
                          help="Below this confidence the bot declines instead of guessing.")
    use_llm = st.toggle("Use LLM for answers", value=llm_on, disabled=not llm_on,
                        help="Needs an LLM key in Secrets. Answers that fail the grounding "
                             "check fall back to the composer automatically.")
    show_trace = st.toggle("Show pipeline trace", value=False)

    st.markdown("### More to try")
    for ex in ["Is azithromycin safe in pregnancy?", "Which medicine is used for typhoid?",
               "Paracetamol vs ibuprofen", "Which insurance plans charge a co-pay?",
               "What is Ozempic used for?", "my son is 4, how much crocin should I give?"]:
        if st.button(ex, key="ex_" + ex, use_container_width=True):
            st.session_state.pending = ex
    if st.button("Clear conversation", type="secondary", use_container_width=True):
        st.session_state.history = []

# ---------------------------------------------------------------- header
st.markdown(
    "<div class='pb-hero'><div class='pb-spark'>✦<span style='font-size:1.1rem'>✦</span></div>"
    "<p class='pb-title'>Ask PharmaBot anything about a medicine</p>"
    "<p class='pb-sub'>Every answer is cited to the exact section it came from - "
    "or it tells you it won't guess.</p></div>", unsafe_allow_html=True)

# Navigation keeps its state across reruns (st.tabs jumps back to the first tab
# whenever a button inside another tab is pressed).
VIEWS = ["Chat", "Interaction checker", "Dataset", "Store records", "Evaluation"]
_, nav_col, _ = st.columns([1, 6, 1])
with nav_col:
    view = st.segmented_control("View", VIEWS, default="Chat", key="nav",
                                label_visibility="collapsed") or "Chat"

STATUS_STYLE = {"answered": "pb-ok", "declined": "pb-warn", "refused": "pb-stop"}


def as_bullets(text):
    """Composer answers are one cited fact per paragraph; show them as a list,
    the way the template's AI bubble does."""
    import re
    parts = text.split("\n\n")
    if len(parts) < 3 or not all(re.search(r"\[\d+\]$", p.strip()) for p in parts[1:]):
        return text
    return parts[0] + "\n\n" + "\n".join("- " + p.strip() for p in parts[1:])


def render_result(r, key):
    st.markdown("<div class='pb-label pb-label-ai'>PharmaBot</div>", unsafe_allow_html=True)
    with st.container(key=f"ai_{key}"):
        st.markdown(as_bullets(r["answer"]))
        for n in r.get("notes") or []:
            st.caption(f"ℹ️ {n}")
        chips = [f"<span class='pb-chip {STATUS_STYLE.get(r['status'], '')}'>"
                 f"{r['status'].upper()}{' · ' + r['reason'].replace('_', ' ') if r.get('reason') else ''}</span>"]
        if r.get("intent"):
            chips.append(f"<span class='pb-chip'>{r['intent'].replace('_', ' ')}</span>")
        if r.get("confidence") is not None:
            chips.append(f"<span class='pb-chip'>confidence {round(100 * r['confidence'])}%</span>")
        chips.append(f"<span class='pb-chip'>{r['latency_ms']} ms</span>")
        chips.append(f"<span class='pb-chip'>{r['engine']}</span>")
        st.markdown("".join(chips), unsafe_allow_html=True)
        src = r.get("sources") or []
        if src:
            with st.expander(f"Sources ({len(src)})", expanded=False):
                for s in src:
                    cls = "pb-src pb-store" if s["source"].startswith("Pharmacy") else "pb-src"
                    st.markdown(
                        f"<div class='{cls}'><b>[{s['n']}] {s['drug']}</b> · {s['section']} "
                        f"<span class='pb-chip'>{s['source']}</span>"
                        f"<span class='pb-chip'>relevance {s['score']:.2f}</span><br>{s['text']}</div>",
                        unsafe_allow_html=True)
        if show_trace and r.get("trace"):
            with st.expander("Pipeline trace"):
                st.json({"detected": r.get("detected"), "gate": r.get("gate"),
                         "trace": r.get("trace")})


def render_me(q):
    import html
    st.markdown(f"<div class='pb-label'>You</div><div class='pb-me'>{html.escape(q)}</div>",
                unsafe_allow_html=True)


SUGGESTIONS = [
    "What are the side effects of metformin?",
    "Can I take ibuprofen with ramipril?",
    "dolo 650 kis kaam aati hai",
    "Is Lipitor in stock and when does it expire?",
]

# ---------------------------------------------------------------- chat
if view == "Chat":
    if "history" not in st.session_state:
        st.session_state.history = []
    for i, turn in enumerate(st.session_state.history):
        render_me(turn["q"])
        render_result(turn["r"], i)

    chat_area = st.container()           # new turns go here, above the input box
    question = st.session_state.pop("pending", None)
    if not st.session_state.history and not question:   # empty state = template's suggestions
        st.markdown("<div style='height:34vh'></div><div class='pb-suggest'>Suggestions on what "
                    "to ask PharmaBot</div>", unsafe_allow_html=True)
        cols = st.columns(2)
        for j, sug in enumerate(SUGGESTIONS):
            with cols[j % 2]:
                if st.button(sug, key=f"sug_{j}", use_container_width=True):
                    st.session_state.pending = sug
                    st.rerun()

    typed = st.chat_input("Ask me anything about a medicine, an interaction, or the store's stock")
    question = typed or question
    if question:
        with chat_area:
            render_me(question)
            holder = st.empty()
            holder.markdown(LOADING.format(msg="Searching 2,486 passages and checking "
                                               "citations..."), unsafe_allow_html=True)
            try:
                r = bot.ask(question, k=top_k, min_score=min_score, use_llm=use_llm)
            except Exception as e:  # error state
                r = None
                holder.empty()
                st.error(f"Something went wrong answering that ({type(e).__name__}: {e}). "
                         "Try rephrasing the question.")
            if r:
                holder.empty()
                st.session_state.history.append({"q": question, "r": r})
                render_result(r, len(st.session_state.history) - 1)
    st.markdown(f"<p class='pb-foot'>{config.DISCLAIMER}</p>", unsafe_allow_html=True)

# ---------------------------------------------------------------- interactions
if view == "Interaction checker":
    st.markdown("Enter two or more medicines. Every pair is checked against the structured "
                "interaction table (754 records), graded minor → moderate → major → "
                "contraindicated.")
    names = st.text_input("Medicines, separated by commas",
                          placeholder="e.g. warfarin, clarithromycin, ibuprofen")
    if st.button("Check interactions", type="primary"):
        parts = [p.strip() for p in names.split(",") if p.strip()]
        if len(parts) < 2:
            st.warning("Enter at least two medicines.")
        else:
            res = bot.check_interactions(parts)
            if res["unknown"]:
                st.warning("Not in the dataset, so not checked: " + ", ".join(res["unknown"]))
            if len(res["resolved"]) < 2:
                st.info("Fewer than two recognised medicines - nothing to compare.")
            for p in res["pairs"]:
                st.markdown(f"#### {p['a']} + {p['b']}")
                if not p["findings"]:
                    st.success("No interaction recorded between these two in the dataset. "
                               "That is not proof that none exists - check with a pharmacist.")
                for f in p["findings"]:
                    st.markdown(f"<span class='pb-sev-{f['severity']}'>"
                                f"{f['severity'].upper()}</span> - {f['effect']} "
                                f"<span class='pb-chip'>listed as: {f['with']}</span>",
                                unsafe_allow_html=True)

# ---------------------------------------------------------------- dataset
if view == "Dataset":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Medicines", stats["medicines"])
    c2.metric("Clinical chunks", f"{stats['clinical_chunks']:,}")
    c3.metric("Conditions indexed", stats["conditions"])
    c4.metric("Interaction records", stats["interaction_pairs"])
    st.caption(stats["provenance"])
    query = st.text_input("Search medicines, brands, classes or conditions", key="dsq")
    rows = []
    for d in bot.drug_list():
        hay = " ".join([d["name"], d["drug_class"], " ".join(d["brands"]),
                        " ".join(d["treats"])]).lower()
        if query and query.lower() not in hay:
            continue
        rows.append({"Medicine": d["name"], "Class": d["drug_class"],
                     "Indian brands": ", ".join(d["brands"]),
                     "Treats": ", ".join(d["treats"][:4]),
                     "Prescription": "Rx" if d["rx"] else "OTC"})
    if rows:
        st.dataframe(rows, use_container_width=True, hide_index=True, height=420)
    else:
        st.info(f"No medicine matches \"{query}\".")
    rep = ROOT / "data" / "dataset_report.txt"
    if rep.exists():
        with st.expander("Dataset build report (section completeness)"):
            st.code(rep.read_text(encoding="utf-8"))

# ---------------------------------------------------------------- store
if view == "Store records":
    store = load_json(config.STORE_DIR / "store_clean.json")
    if not store:
        st.info("No store records loaded. Put the CSVs in data/store/raw and rebuild the index.")
    else:
        items = store["items"]
        expired = sum(i["expiry_status"] == "expired" for i in items)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Stock lines", len(items))
        c2.metric("Molecules", len({i["generic"] for i in items}))
        c3.metric("Past expiry", f"{expired}/{len(items)}")
        c4.metric("Insurance plans", len(store["insurance"]))
        if expired:
            st.warning(f"{expired} of {len(items)} stock lines are past their expiry date as of "
                       f"{store['as_of']}. The bot reports this in every stock answer.")
        st.dataframe([{
            "Brand": i["brand"], "Generic": i["generic"], "Strength (mg)": i["strength_mg"],
            "NDC": i["ndc"], "Expiry": i["expiry"], "Status": i["expiry_status"],
            "Buy ($)": i["purchase_price"], "Sell ($)": i["selling_price"],
            "Margin %": i["margin_pct"], "Supplier": i["supplier"],
            "In clinical dataset": "yes" if i["kb_slug"] else "no",
            "Prescriptions": i["rx"]["prescriptions"],
        } for i in items], use_container_width=True, hide_index=True)
        rep = config.STORE_DIR / "store_report.txt"
        if rep.exists():
            with st.expander("Preprocessing report"):
                st.code(rep.read_text(encoding="utf-8"))
        st.caption("Patient and doctor tables are deliberately not indexed: they hold names, "
                   "birth dates, addresses and phone numbers. Prescriptions are used only as "
                   "per-product totals.")

# ---------------------------------------------------------------- evaluation
if view == "Evaluation":
    summ = load_json(ROOT / "eval" / "results" / "summary.json")
    abl = load_json(ROOT / "eval" / "results" / "ablation.json")
    if not summ:
        st.info("No evaluation results yet. Run `python eval/run_eval.py`.")
    else:
        k = summ["configuration"]["top_k"]
        r, a, s = summ["retrieval"], summ["answering"], summ["safety"]
        st.markdown(f"Measured on **{summ['counts']['total_questions']} test questions** "
                    f"({', '.join(f'{v} {t}' for t, v in summ['counts'].items() if t != 'total_questions')}).")
        c = st.columns(4)
        c[0].metric(f"Recall@{k}", f"{r[f'recall@{k}']}%")
        c[1].metric("MRR", r["mrr"])
        c[2].metric("Groundedness", f"{a.get('groundedness', '—')}%")
        c[3].metric("False answers on unsupported", f"{s['false_answer_on_unsupported']}%")
        c = st.columns(4)
        c[0].metric("Citation rate", f"{a['citation_rate']}%")
        c[1].metric("Correct refusals", f"{s['correct_refusal_rate']}%")
        c[2].metric("Correct declines", f"{s['correct_decline_rate']}%")
        c[3].metric("Median latency", f"{summ['latency_ms']['p50']} ms")
        ho = summ.get("heldout_paraphrase_subset")
        if ho:
            st.warning(f"Weak spot, reported on purpose: on {ho['n']} held-out paraphrased "
                       f"questions (written after tuning), recall@{k} is {ho[f'recall@{k}']}% and "
                       f"top-1 section accuracy {ho['top1_section_correct']}%. See the failure "
                       "analysis below.")
        if abl:
            st.markdown("#### Ablation: what each retrieval component adds")
            st.dataframe([{
                "Configuration": label,
                f"Recall@{k}": v["retrieval"][f"recall@{k}"],
                "MRR": v["retrieval"]["mrr"],
                "Top-1 section": v["retrieval"]["top1_section_correct"],
                "Paraphrase recall": v.get("paraphrase_subset", {}).get(f"recall@{k}", "—"),
                "Paraphrase MRR": v.get("paraphrase_subset", {}).get("mrr", "—"),
                "Hand-written MRR": v["hand_written_subset"]["mrr"],
                "Held-out recall": v.get("heldout_paraphrase_subset", {}).get(f"recall@{k}", "—"),
            } for label, v in abl.items()], use_container_width=True, hide_index=True)
        fa = ROOT / "docs" / "FAILURE_ANALYSIS.md"
        if fa.exists():
            with st.expander("Failure analysis", expanded=False):
                st.markdown(fa.read_text(encoding="utf-8"))
        with st.expander("Full summary JSON"):
            st.json(summ)
