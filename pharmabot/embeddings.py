"""Embedding models: turn a chunk or a question into a dense vector.

Three interchangeable backends, all producing L2-normalised float32 vectors so
that inner product == cosine similarity in the vector store:

  minilm-onnx   sentence-transformers/all-MiniLM-L6-v2 run through fastembed
                (ONNX runtime, no PyTorch). 384 dimensions. The default on any
                machine with internet the first time (Streamlit Cloud, a laptop).
  minilm-torch  the same model through sentence-transformers + PyTorch, used
                only if fastembed is not installed but sentence-transformers is.
  lsa           Latent Semantic Analysis trained on this corpus: word 1-2 gram
                tf-idf followed by a 256-dimension truncated SVD. Needs no
                download, so it is the guaranteed offline fallback and the model
                the shipped, pre-built index uses.

Why all-MiniLM-L6-v2 as the main model:
  * It is trained for semantic similarity of short texts with a contrastive
    objective on ~1B sentence pairs, which is exactly the job: match a
    question ("can it hurt my kidneys") to a passage ("acute kidney injury").
  * 384 dimensions and 22M parameters: 2.5k chunks embed in well under a minute
    on a CPU, a query in a few milliseconds, and the index is ~4 MB.
  * Its 256-token input limit sits comfortably above our 160-word chunks, so
    nothing is truncated (this is one reason the chunk size is 160 words).

Why keep LSA as well: medical wording is full of rare exact terms (drug names,
"QT prolongation") that a general-purpose model can blur, and an offline model
means the demo cannot fail on a blocked download. The ablation in
eval/results/ablation.json measures what each one adds.
"""
import hashlib
import json
import pickle

from . import config

MINILM = "sentence-transformers/all-MiniLM-L6-v2"


def _normalise_rows(m):
    import numpy as np
    m = np.asarray(m, dtype="float32")
    norms = np.linalg.norm(m, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return m / norms


class MiniLMOnnx:
    name = "minilm-onnx"
    label = "all-MiniLM-L6-v2 (ONNX via fastembed)"
    dim = 384

    def __init__(self):
        from fastembed import TextEmbedding
        self.model = TextEmbedding(model_name=MINILM, cache_dir=str(config.MODEL_CACHE))

    def encode(self, texts, batch_size=64):
        return _normalise_rows(list(self.model.embed(list(texts), batch_size=batch_size)))


class MiniLMTorch:
    name = "minilm-torch"
    label = "all-MiniLM-L6-v2 (sentence-transformers)"
    dim = 384

    def __init__(self):
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(MINILM, cache_folder=str(config.MODEL_CACHE))

    def encode(self, texts, batch_size=64):
        return _normalise_rows(self.model.encode(list(texts), batch_size=batch_size,
                                                 show_progress_bar=False))


class LSA:
    """tf-idf (word unigrams + bigrams, sublinear tf) -> TruncatedSVD -> L2 norm.

    Trained on the chunk corpus itself, so its 256 latent dimensions are the
    co-occurrence patterns of *this* pharmacy text: "nephrotoxicity", "kidney"
    and "renal" end up close because they keep appearing in the same sections.
    """
    name = "lsa"
    label = "LSA-256 (tf-idf + SVD, trained on this corpus)"

    def __init__(self, path=None):
        self.path = path or (config.INDEX_DIR / "lsa_model.pkl")
        self.vectorizer = self.svd = None
        self.dim = config.LSA_DIM
        if self.path.exists():
            with open(self.path, "rb") as fh:
                saved = pickle.load(fh)
            self.vectorizer, self.svd = saved["vectorizer"], saved["svd"]
            self.dim = self.svd.n_components

    @property
    def fitted(self):
        return self.svd is not None

    def fit(self, texts):
        from sklearn.decomposition import TruncatedSVD
        from sklearn.feature_extraction.text import TfidfVectorizer
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.6,
                                          sublinear_tf=True, strip_accents="unicode")
        x = self.vectorizer.fit_transform(texts)
        dim = min(config.LSA_DIM, x.shape[1] - 1, x.shape[0] - 1)
        self.svd = TruncatedSVD(n_components=dim, algorithm="randomized", n_iter=7,
                                random_state=42)
        self.svd.fit(x)
        self.dim = dim
        # Only kept for introspection and huge (every pruned term): dropping it
        # takes the saved model from ~38 MB to ~2 MB with identical output.
        self.vectorizer.stop_words_ = None
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "wb") as fh:
            pickle.dump({"vectorizer": self.vectorizer, "svd": self.svd}, fh)
        return self

    def encode(self, texts, batch_size=None):
        return _normalise_rows(self.svd.transform(self.vectorizer.transform(list(texts))))


def corpus_fingerprint(texts):
    h = hashlib.sha1()
    for t in texts:
        h.update(t.encode("utf-8"))
        h.update(b"\0")
    return h.hexdigest()[:16]


def _model_reachable(timeout=4):
    """True if MiniLM is already cached or Hugging Face answers quickly.

    Without this check an offline machine waits ~40 s for the model library's
    own download retries before falling back, which is a terrible first load.
    """
    cache = config.MODEL_CACHE
    if cache.exists() and any(cache.rglob("*.onnx")) or any(cache.rglob("*.safetensors")) \
            if cache.exists() else False:
        return True
    import urllib.request
    try:
        req = urllib.request.Request("https://huggingface.co/api/models/" + MINILM,
                                     method="HEAD")
        urllib.request.urlopen(req, timeout=timeout)
        return True
    except Exception:
        return False


def load_embedder(texts, prefer=None, log=None):
    """Pick the best embedding model that actually works on this machine.

    `prefer` is "auto" (default), "minilm" or "lsa". Every failure is caught and
    recorded, so a blocked model download degrades to LSA instead of crashing
    the app; the reason is shown in the UI and the trace.
    """
    prefer = (prefer or config.EMBED_BACKEND).lower()
    notes = []
    if prefer in ("auto", "minilm") and not _model_reachable():
        notes.append("all-MiniLM-L6-v2 is not cached and huggingface.co is unreachable "
                     "(offline or blocked network) - using the offline LSA model")
        prefer = "lsa"
    if prefer in ("auto", "minilm"):
        for cls in (MiniLMOnnx, MiniLMTorch):
            try:
                emb = cls()
                emb.encode(["warm-up"])          # forces the download / load now
                return emb, notes
            except Exception as e:                # ImportError, network, disk...
                notes.append(f"{cls.name} unavailable: {type(e).__name__}: {str(e)[:120]}")
    lsa = LSA()        # fitted (or re-fitted) by the vector store when needed
    if log:
        for n in notes:
            log(n)
    return lsa, notes


def describe(emb):
    return {"backend": emb.name, "model": emb.label, "dim": int(emb.dim)}


def manifest_matches(path, emb, fingerprint, n):
    try:
        m = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    return (m.get("backend") == emb.name and m.get("fingerprint") == fingerprint
            and m.get("count") == n and m.get("dim") == emb.dim)
