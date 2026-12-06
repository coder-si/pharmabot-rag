"""Turn the dataset into retrievable, citable chunks.

One chunk per (medicine, section). A section longer than CHUNK_WORDS is split
with an overlap, so a sentence cut at a boundary still appears whole in one
chunk. Every chunk carries a header naming the medicine and the section, which
is what lets a citation point at an exact place in the dataset.
"""
import json

from . import config


def split_words(text, size, overlap):
    words = text.split()
    if len(words) <= size:
        return [" ".join(words)]
    step = max(1, size - overlap)
    out = []
    for start in range(0, len(words), step):
        piece = words[start:start + size]
        if len(piece) < 25 and out:       # tiny tail already covered by overlap
            break
        out.append(" ".join(piece))
        if start + size >= len(words):
            break
    return out


def build_chunks(dataset):
    chunks = []
    for d in dataset["drugs"]:
        brands = ", ".join(d["brand_names_india"][:5])
        names = " / ".join([d["name"]] + d["brand_names_india"][:4] + d["aliases"][:4])
        for section, text in d["sections"].items():
            parts = split_words(text, config.CHUNK_WORDS, config.CHUNK_OVERLAP)
            for j, piece in enumerate(parts):
                header = f"Medicine: {d['name']}"
                if brands:
                    header += f" (brands: {brands})"
                header += f" | Section: {section}"
                chunks.append({
                    "id": len(chunks),
                    "source": "kb",
                    "drug_id": d["id"],
                    "slug": d["slug"],
                    "drug": d["name"],
                    "drug_class": d["drug_class"],
                    "section": section,
                    "part": j + 1,
                    "parts": len(parts),
                    "text": piece,
                    # What the rankers actually index: header + searchable names + body.
                    "index_text": f"{header}\n{names}\n{piece}",
                    "brands": d["brand_names_india"],
                    "aliases": d["aliases"],
                    "treats": d["treats"],
                    "rx": d["prescription_required"],
                    "schedule": d["schedule_india"],
                })
    return chunks


def build_all_chunks(dataset):
    """Clinical chunks first, then the pharmacy store records (if present).

    Both sources live in one index so one query is ranked once, but every chunk
    carries `source` ("kb" or "store") and the retriever filters on it: a
    clinical question never gets a price list as its answer, and a stock
    question never gets a side-effect paragraph.
    """
    from . import store as S
    chunks = build_chunks(dataset)
    if (config.STORE_DIR / "raw" / "DRUGS.csv").exists():
        st, log = S.build_store(kb_drugs=dataset["drugs"])
        S.write_store(st, log)
        kb = {d["slug"]: d for d in dataset["drugs"]}
        chunks += S.build_store_chunks(st, len(chunks), kb)
    return chunks


def write_chunks(chunks, path=None):
    path = path or config.CHUNKS
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for c in chunks:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    return path


def read_chunks(path=None):
    path = path or config.CHUNKS
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh]
