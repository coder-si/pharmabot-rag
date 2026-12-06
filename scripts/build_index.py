"""STEP 2 - Build the retrieval index: chunks, embeddings and the FAISS vector store.

    python scripts/build_index.py
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pharmabot import chunking, config  # noqa: E402
from pharmabot.retrieval import Retriever  # noqa: E402


def main():
    if not config.DATASET.exists():
        raise SystemExit("No dataset. Run: python scripts/build_dataset.py")
    dataset = json.loads(config.DATASET.read_text(encoding="utf-8"))
    chunks = chunking.build_all_chunks(dataset)
    chunking.write_chunks(chunks)
    sizes = [len(c["text"].split()) for c in chunks]
    n_store = sum(c.get("source") == "store" for c in chunks)
    print(f"{len(dataset['drugs'])} medicines -> {len(chunks) - n_store} clinical chunks "
          f"+ {n_store} store-record chunks "
          f"(avg {sum(sizes)//len(sizes)} words, max {max(sizes)})")

    t0 = time.perf_counter()
    r = Retriever(chunks, log=print)
    build_s = round(time.perf_counter() - t0, 2)
    stats = {
        "medicines": len(dataset["drugs"]),
        "chunks": len(chunks),
        "clinical_chunks": len(chunks) - n_store,
        "store_chunks": n_store,
        "chunk_words": config.CHUNK_WORDS,
        "chunk_overlap_words": config.CHUNK_OVERLAP,
        "avg_chunk_words": sum(sizes) // len(sizes),
        "max_chunk_words": max(sizes),
        "vocabulary_terms": len(r.bm25.idf),
        "char_ngram_features": len(r.chars.idf),
        "rankers": r.backends,
        "vector_store": r.dense.store.info() if r.dense.ok else None,
        "dense_notes": r.dense.notes,
        "build_seconds": build_s,
    }
    config.STATS.write_text(json.dumps(stats, indent=1), encoding="utf-8")
    print(json.dumps(stats, indent=1))
    print(f"\nIndex written to {config.INDEX_DIR}")


if __name__ == "__main__":
    main()
