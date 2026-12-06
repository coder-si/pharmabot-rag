"""Every tunable setting in one place, so each design choice is easy to explain and change."""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
INDEX_DIR = DATA_DIR / "index"
DATASET = DATA_DIR / "pharmacy_dataset.json"
DISEASE_INDEX = DATA_DIR / "disease_index.json"
CHUNKS = INDEX_DIR / "chunks.jsonl"
STATS = INDEX_DIR / "index_stats.json"

# ---- Chunking -------------------------------------------------------------
# One chunk per (drug, section) keeps "side effects" from bleeding into
# "dosage". Long sections are split with an overlap so a sentence cut at a
# boundary still appears whole somewhere.
CHUNK_WORDS = 160
CHUNK_OVERLAP = 32          # 20 percent

# ---- Retrieval ------------------------------------------------------------
TOP_K = 5                   # chunks handed to the answer composer
CANDIDATES = 40             # chunks each ranker contributes to fusion
BM25_K1 = 1.5
BM25_B = 0.75
RRF_K = 60                  # reciprocal rank fusion constant
W_BM25 = 1.0                # fusion weights
W_CHAR = 0.6
W_DENSE = 0.8               # dense ranker weight (see eval/results/ablation.json)
BOOST_DRUG = 3.0            # chunk belongs to a drug named in the question
BOOST_SECTION = 2.0         # chunk's section matches the detected intent
BOOST_ALIAS = 1.0           # matched via brand name or alias
MIN_SCORE = 0.22            # below this the bot declines instead of guessing

# ---- Dense embeddings + vector store (part of the core pipeline) ----------
# auto: all-MiniLM-L6-v2 if it can be loaded (fastembed/ONNX first, then
# sentence-transformers), otherwise the offline LSA model trained on this corpus.
# minilm: same as auto (falls back to LSA rather than crash). lsa: offline only.
# off: sparse rankers only (used by the ablation study).
EMBED_BACKEND = os.getenv("PHARMABOT_EMBED", "auto").lower()   # auto | minilm | lsa | off
USE_DENSE = "off" if EMBED_BACKEND == "off" else "on"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LSA_DIM = 256
MODEL_CACHE = Path(os.getenv("PHARMABOT_MODEL_CACHE", str(ROOT / ".model_cache")))

# ---- Second source: pharmacy store records (archive.zip CSVs) --------------
STORE_DIR = DATA_DIR / "store"
TODAY = os.getenv("PHARMABOT_TODAY", "")      # override "today" for expiry checks (tests)

# ---- LLM generation (optional: the grounded composer is the fallback) ------
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "none").lower()   # none|gemini|groq|openai|ollama
LLM_MODEL = os.getenv("LLM_MODEL", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
TEMPERATURE = 0.1
PROMPT_VERSION = os.getenv("PROMPT_VERSION", "v4")

# ---- Server ---------------------------------------------------------------
HOST = os.getenv("PHARMABOT_HOST", "127.0.0.1")
PORT = int(os.getenv("PHARMABOT_PORT", "7860"))

DISCLAIMER = ("Educational reference compiled from standard drug information. "
              "Not medical advice - always confirm against the current product label "
              "and consult a doctor or pharmacist before taking or changing any medicine.")
