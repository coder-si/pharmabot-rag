"""Vector store: a persisted FAISS index over the chunk embeddings.

Setup and indexing
  * One vector per chunk, in chunk-id order, so FAISS row i == chunk id i and
    the chunk metadata (medicine, section, source) never has to live inside the
    index itself.
  * IndexFlatIP over L2-normalised vectors = exact cosine-similarity search.
    With ~2.5k vectors an exact search takes about a millisecond, so an
    approximate index (IVF, HNSW) would add recall loss and tuning for no gain.
    The code switches to HNSW automatically above 50k vectors, should the
    dataset ever grow that far.
  * Saved to data/index/vectors_<backend>.faiss next to a manifest recording
    the embedding model, dimension, vector count and a fingerprint of the chunk
    texts. If any of those disagree with the current corpus the index is
    rebuilt, so a stale index can never silently answer from old text.
  * If faiss is not installed, the same vectors are searched with a NumPy
    matrix product. Results are identical; only the storage format differs.
"""
import json
import time

from . import config
from .embeddings import LSA, corpus_fingerprint, describe, manifest_matches

HNSW_THRESHOLD = 50_000


class VectorStore:
    def __init__(self, embedder, texts, index_dir=None, log=None):
        import numpy as np
        self.np = np
        self.embedder = embedder
        self.index_dir = index_dir or config.INDEX_DIR
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.n = len(texts)
        self.fingerprint = corpus_fingerprint(texts)
        stem = f"vectors_{embedder.name}"
        self.vec_path = self.index_dir / f"{stem}.npy"
        self.faiss_path = self.index_dir / f"{stem}.faiss"
        self.manifest_path = self.index_dir / f"{stem}.json"
        try:
            import faiss
            self.faiss = faiss
        except Exception:
            self.faiss = None

        t0 = time.perf_counter()
        self.rebuilt = False
        lsa_ready = not isinstance(embedder, LSA) or embedder.fitted
        if lsa_ready and self.vec_path.exists() and \
                manifest_matches(self.manifest_path, embedder, self.fingerprint, self.n):
            self.vectors = np.load(self.vec_path)
        else:
            if isinstance(embedder, LSA):
                embedder.fit(texts)            # retrain on the current corpus
            if log:
                log(f"building {embedder.name} vector index for {self.n} chunks")
            self.vectors = embedder.encode(texts).astype("float32")
            np.save(self.vec_path, self.vectors)
            self.rebuilt = True
        self.index = self._make_index()
        if self.rebuilt:
            self._write_manifest()
        self.build_seconds = round(time.perf_counter() - t0, 2)

    def _make_index(self):
        if self.faiss is None:
            return None
        if self.faiss_path.exists() and not self.rebuilt:
            idx = self.faiss.read_index(str(self.faiss_path))
            if idx.ntotal == self.n:
                return idx
        d = self.vectors.shape[1]
        if self.n > HNSW_THRESHOLD:
            idx = self.faiss.IndexHNSWFlat(d, 32, self.faiss.METRIC_INNER_PRODUCT)
        else:
            idx = self.faiss.IndexFlatIP(d)
        idx.add(self.vectors)
        self.faiss.write_index(idx, str(self.faiss_path))
        return idx

    def _write_manifest(self):
        info = describe(self.embedder)
        info.update({
            "count": self.n,
            "fingerprint": self.fingerprint,
            "store": "faiss.IndexFlatIP" if self.faiss else "numpy (faiss not installed)",
            "metric": "cosine (inner product of L2-normalised vectors)",
            "built_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        })
        self.manifest_path.write_text(json.dumps(info, indent=2), encoding="utf-8")

    @property
    def kind(self):
        if self.index is None:
            return "NumPy exact search"
        return "FAISS " + type(self.index).__name__

    def search(self, query, limit):
        q = self.embedder.encode([query]).astype("float32")
        if self.index is not None:
            scores, ids = self.index.search(q, limit)
            return [(int(i), float(s)) for i, s in zip(ids[0], scores[0]) if i >= 0]
        sims = self.vectors @ q[0]
        order = self.np.argsort(-sims)[:limit]
        return [(int(i), float(sims[i])) for i in order]

    def info(self):
        d = describe(self.embedder)
        d.update({"store": self.kind, "vectors": self.n, "build_seconds": self.build_seconds,
                  "metric": "cosine"})
        return d
