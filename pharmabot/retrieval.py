"""Hybrid retrieval: BM25 + character n-gram cosine + dense embeddings (FAISS),
fused by reciprocal rank fusion, with metadata boosts.

Why hybrid rather than a single vector index:
  * BM25 is exact and explainable, and nails questions that name a drug and a
    section ("metformin side effects").
  * Character n-gram cosine survives typos and partial names ("metformine",
    "azithral 500"), where a word-level index scores zero.
  * Reciprocal rank fusion combines rankings without needing the two scores to
    live on the same scale, which is the usual failure of naive score addition.
  * Metadata boosts encode what we actually know: if the question names a drug,
    that drug's chunks should win; if it asks about a section, that section's
    chunks should win.
  * Dense embeddings in a FAISS vector store catch paraphrases that share no
    words with the passage ("can it damage my kidneys" vs "nephrotoxicity").
    The embedding model is all-MiniLM-L6-v2 when it can be loaded, otherwise an
    LSA model trained on this corpus (see embeddings.py and vector_store.py).
"""
import json
import math
import os
from collections import Counter, defaultdict

from . import config
from .text import char_ngrams, tokens


class BM25:
    """Okapi BM25 over the chunk corpus. Pure Python; 2,500 chunks is nothing."""

    def __init__(self, docs_tokens, k1=config.BM25_K1, b=config.BM25_B):
        self.k1, self.b = k1, b
        self.N = len(docs_tokens)
        self.doc_len = [len(t) for t in docs_tokens]
        self.avgdl = (sum(self.doc_len) / self.N) if self.N else 0.0
        self.tf = [Counter(t) for t in docs_tokens]
        df = Counter()
        for t in docs_tokens:
            df.update(set(t))
        self.idf = {w: math.log(1 + (self.N - n + 0.5) / (n + 0.5)) for w, n in df.items()}
        self.postings = defaultdict(list)
        for i, c in enumerate(self.tf):
            for w in c:
                self.postings[w].append(i)

    def search(self, query_tokens, limit):
        scores = defaultdict(float)
        for w in query_tokens:
            idf = self.idf.get(w)
            if idf is None:
                continue
            for i in self.postings[w]:
                f = self.tf[i][w]
                denom = f + self.k1 * (1 - self.b + self.b * self.doc_len[i] / (self.avgdl or 1))
                scores[i] += idf * f * (self.k1 + 1) / (denom or 1)
        return sorted(scores.items(), key=lambda kv: -kv[1])[:limit]


class CharIndex:
    """Cosine similarity over character-trigram tf-idf vectors (typo tolerant)."""

    def __init__(self, docs_text, n=3):
        self.n = n
        self.vectors, df = [], Counter()
        grams_per_doc = []
        for t in docs_text:
            g = Counter(char_ngrams(t, n))
            grams_per_doc.append(g)
            df.update(set(g))
        N = max(1, len(docs_text))
        self.idf = {g: math.log(1 + N / (c + 0.5)) for g, c in df.items()}
        self.postings = defaultdict(list)
        for i, g in enumerate(grams_per_doc):
            vec = {k: (1 + math.log(v)) * self.idf.get(k, 0.0) for k, v in g.items()}
            norm = math.sqrt(sum(x * x for x in vec.values())) or 1.0
            vec = {k: v / norm for k, v in vec.items()}
            self.vectors.append(vec)
            for k in vec:
                self.postings[k].append(i)

    def search(self, query, limit):
        q = Counter(char_ngrams(query, self.n))
        qv = {k: (1 + math.log(v)) * self.idf.get(k, 0.0) for k, v in q.items()}
        norm = math.sqrt(sum(x * x for x in qv.values())) or 1.0
        qv = {k: v / norm for k, v in qv.items()}
        scores = defaultdict(float)
        for g, w in qv.items():
            if w == 0.0:
                continue
            for i in self.postings.get(g, ()):
                dv = self.vectors[i].get(g)
                if dv:
                    scores[i] += w * dv
        return sorted(scores.items(), key=lambda kv: -kv[1])[:limit]


class DenseIndex:
    """Dense ranker: embedding model + persisted FAISS vector store.

    Any failure here (missing package, blocked download) leaves the bot
    running on the two sparse rankers, and the reason is reported in
    `self.notes` so the UI can show it rather than hide it.
    """

    def __init__(self, docs_text, log=None):
        self.ok = False
        self.notes = []
        self.store = None
        if config.USE_DENSE == "off":
            self.notes.append("dense ranker switched off (PHARMABOT_EMBED=off)")
            return
        try:
            from .embeddings import load_embedder
            from .vector_store import VectorStore
            embedder, self.notes = load_embedder(docs_text, log=log)
            self.store = VectorStore(embedder, docs_text, log=log)
            self.ok = True
        except Exception as e:
            self.notes.append(f"dense ranker unavailable: {type(e).__name__}: {str(e)[:160]}")

    @property
    def label(self):
        return self.store.embedder.label if self.ok else "none"

    def search(self, query, limit):
        if not self.ok:
            return []
        return self.store.search(query, limit)


def rrf(rankings, weights, k=config.RRF_K):
    """Weighted reciprocal rank fusion: score = sum(w / (k + rank))."""
    fused = defaultdict(float)
    for ranking, w in zip(rankings, weights):
        for rank, (doc_id, _score) in enumerate(ranking, start=1):
            fused[doc_id] += w / (k + rank)
    return fused


class Retriever:
    def __init__(self, chunks, log=None):
        self.chunks = chunks
        texts = [c["index_text"] for c in chunks]
        self.bm25 = BM25([tokens(t) for t in texts])
        self.chars = CharIndex(texts)
        self.dense = DenseIndex(texts, log=log)
        self.by_slug = defaultdict(list)
        self.by_section = defaultdict(list)
        for i, c in enumerate(chunks):
            self.by_slug[c["slug"]].append(i)
            self.by_section[c["section"]].append(i)

    @property
    def backends(self):
        b = ["BM25", "char-trigram tf-idf"]
        if self.dense.ok:
            b.append(f"dense: {self.dense.store.embedder.name} + {self.dense.store.kind}")
        return b

    def search(self, query, k=config.TOP_K, drug_slugs=(), sections=(), alias_hit=False,
               candidates=config.CANDIDATES, sources=("kb",)):
        """Return (hits, trace). hits are dicts with a normalised 0-1 score.

        `sources` keeps the two knowledge sources apart: clinical questions
        search only "kb" chunks, store questions only "store" chunks.
        """
        qt = tokens(query)
        rank_bm = self.bm25.search(qt, candidates)
        rank_ch = self.chars.search(query, candidates)
        rankings, weights, names = [rank_bm, rank_ch], [config.W_BM25, config.W_CHAR], ["bm25", "char"]
        rank_de = self.dense.search(query, candidates) if self.dense.ok else []
        if rank_de:
            rankings.append(rank_de)
            weights.append(config.W_DENSE)
            names.append("dense")

        fused = rrf(rankings, weights)
        if sources:
            src = set(sources)
            fused = {i: v for i, v in fused.items()
                     if self.chunks[i].get("source", "kb") in src}
            if not fused:      # source filter emptied the pool: rank that source directly
                pool = [i for i, c in enumerate(self.chunks) if c.get("source", "kb") in src]
                qt_ = set(qt)
                fused = {i: 1e-4 * len(qt_ & set(tokens(self.chunks[i]["index_text"])))
                         for i in pool}

        # Hard restriction: when the question clearly names medicines, search
        # only their chunks. Without this, "side effects of metformin" happily
        # returns glipizide's side effects, because the texts look alike.
        if drug_slugs:
            allowed = {i for s in drug_slugs for i in self.by_slug.get(s, [])
                       if not sources or self.chunks[i].get("source", "kb") in sources}
            if allowed:
                # If no ranker surfaced the named medicine's chunks, seed them
                # rather than fall back to a different medicine's text.
                fused = {i: v for i, v in fused.items() if i in allowed} or \
                    {i: 1e-4 for i in allowed}

        # Soft boosts for what the router worked out about the question.
        boosted = {}
        for i, v in fused.items():
            c = self.chunks[i]
            mult = 1.0
            if drug_slugs and c["slug"] in drug_slugs:
                mult += config.BOOST_DRUG
            if sections:
                if c["section"] in sections:
                    mult += config.BOOST_SECTION
                else:
                    # Demote, rather than exclude: the chunk stays available as a
                    # source the user can open, but it will not outrank the
                    # section actually asked about.
                    mult *= 0.45
            if alias_hit and c["slug"] in drug_slugs:
                mult += config.BOOST_ALIAS
            boosted[i] = v * mult

        order = sorted(boosted.items(), key=lambda kv: -kv[1])[:k]
        top = order[0][1] if order else 0.0
        hits = []
        for i, sc in order:
            c = dict(self.chunks[i])
            c["score"] = round(sc / top, 3) if top else 0.0
            c["raw_score"] = round(sc, 6)
            hits.append(c)

        trace = {
            "rankers": names,
            "weights": weights,
            "candidates_per_ranker": candidates,
            "fused_pool": len(fused),
            "restricted_to_drugs": list(drug_slugs),
            "boosted_sections": list(sections),
            "top_raw": round(top, 6),
            "per_ranker_top": {
                n: [{"drug": self.chunks[i]["drug"], "section": self.chunks[i]["section"],
                     "score": round(s, 4)} for i, s in r[:3]]
                for n, r in zip(names, rankings)},
        }
        return hits, trace


def confidence(hits, query, drug_found, section_found):
    """A single 0-1 confidence used by the relevance gate.

    Built from things we can actually measure: how much of the question's
    vocabulary appears in the retrieved text, whether a known medicine was
    identified, whether the asked-for section was retrieved, and how far the
    best hit stands above the rest.
    """
    if not hits:
        return 0.0
    qt = set(tokens(query))
    if not qt:
        return 0.0
    best = hits[0]
    overlap = len(qt & set(tokens(best["index_text"]))) / len(qt)
    margin = 1.0
    if len(hits) > 1 and hits[0]["raw_score"]:
        margin = min(1.0, (hits[0]["raw_score"] - hits[1]["raw_score"]) / hits[0]["raw_score"] + 0.5)
    score = 0.45 * overlap + 0.2 * margin
    if drug_found:
        score += 0.25
    if section_found:
        score += 0.10
    return round(min(1.0, score), 3)
