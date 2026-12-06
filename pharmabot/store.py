"""Second knowledge source: the pharmacy store's own records.

The raw tables (data/store/raw/*.csv) are a small relational pharmacy database:

  DRUGS          25 stock lines: brand, generic, NDC, strength, expiry, supplier,
                 purchase and selling price
  SUPPLIER       2 wholesalers
  INSURANCE      7 insurance plans and whether they charge a co-pay
  PRESCRIPTIONS  15 prescriptions (patient id, physician id, NDC, qty, refills)
  PATIENT        13 patients - names, birth dates, addresses, phone numbers
  DOCTOR         9 physicians - names, addresses, phone numbers

What the chatbot indexes, and what it deliberately does not:

  * Indexed: stock lines, suppliers, insurance plans, and prescription activity
    aggregated per product (how many prescriptions, units, refills).
  * Not indexed: PATIENT and DOCTOR rows, and the patient/physician ids on each
    prescription. A public chatbot that will tell anyone "which medicines does
    Huda Saleh take" is a privacy breach, however small the dataset. The
    aggregate numbers answer the operational questions without exposing anyone.

Preprocessing (every step is logged in data/store/store_report.txt):

  1. Generic names are spell-corrected and linked to the clinical dataset
     ("sprinolactone" -> spironolactone, "ibuprophen" -> ibuprofen,
     "acetaminophen" -> paracetamol), so a store record and a clinical record
     for the same molecule share one identity.
  2. "isosorbide" is resolved to isosorbide mononitrate, because the brand on
     the same row (Imdur) is the mononitrate.
  3. The "dosage" column is a strength in mg and is renamed accordingly.
  4. Expiry "MM/YY" becomes the last day of that month, and every line gets a
     status against today's date: expired, expiring within 90 days, or in date.
  5. Margin (selling - purchase price) and margin % are derived.
  6. Prescription status is blank on 4 rows; it is kept as "not recorded"
     rather than guessed.
"""
import calendar
import csv
import datetime as dt
import difflib
import json
import re

from . import config

SECTION = "Store inventory (pharmacy records)"
SOURCE_LABEL = "Pharmacy store records"

# Explicit corrections, each with the reason it is safe to make.
GENERIC_FIXES = {
    "sprinolactone": ("spironolactone", "misspelling (brand Aldactone = spironolactone)"),
    "ibuprophen": ("ibuprofen", "misspelling (brand Motrin = ibuprofen)"),
    "isosorbide": ("isosorbide mononitrate", "brand Imdur is isosorbide mononitrate"),
    "acetaminophen": ("paracetamol", "US name; the clinical dataset uses paracetamol"),
}

# Questions about the store itself, not about the medicine.
STORE_CUES = [
    "in stock", "stock", "inventory", "do you have", "do you sell", "available in store",
    "ndc", "expiry", "expire", "expired", "expiration", "exp date", "best before",
    "supplier", "wholesaler", "who supplies", "supplied by", "cardinal", "mckesson",
    "purchase price", "cost price", "buying price", "selling price", "sell price",
    "sale price", "store price", "margin", "profit", "markup", "mark-up",
    "insurance", "insurer", "co-pay", "copay", "co pay", "molina", "bluecross",
    "blue cross", "blueshield", "blue shield", "unitedhealth", "meridian",
    "priorityhealth", "alliance", "refill", "prescriptions filled",
    "how many prescriptions", "most prescribed", "picked up", "store records",
]


def today():
    if config.TODAY:
        return dt.date.fromisoformat(config.TODAY)
    return dt.date.today()


def _read(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return [{k.strip(): (v or "").strip() for k, v in row.items()} for row in csv.DictReader(fh)]


def _expiry(mm_yy):
    m, y = mm_yy.split("/")
    year, month = 2000 + int(y), int(m)
    return dt.date(year, month, calendar.monthrange(year, month)[1])


def _link(generic, kb_names):
    """Map a store generic name to a clinical-dataset slug, or None."""
    g = generic.lower()
    for slug, name in kb_names.items():                    # exact name first
        if g == re.sub(r"\s*\(.*?\)", "", name.lower()) or g == slug:
            return slug
    for slug, name in kb_names.items():                    # then a bracketed alias
        inner = re.findall(r"\((.*?)\)", name.lower())
        if g in inner:
            return slug
    cand = difflib.get_close_matches(g, [re.sub(r"\s*\(.*?\)", "", n.lower())
                                         for n in kb_names.values()], n=1, cutoff=0.92)
    if cand:
        for slug, name in kb_names.items():
            if re.sub(r"\s*\(.*?\)", "", name.lower()) == cand[0]:
                return slug
    return None


def build_store(raw_dir=None, kb_drugs=None):
    """Clean and join the raw tables. Returns (store, report_lines)."""
    raw_dir = raw_dir or (config.STORE_DIR / "raw")
    kb_drugs = kb_drugs or []
    kb_names = {d["slug"]: d["name"] for d in kb_drugs}
    log = []
    now = today()

    suppliers = {r["supID"]: r for r in _read(raw_dir / "SUPPLIER.csv")}
    insurance = _read(raw_dir / "INSURANCE.csv")
    rx_rows = _read(raw_dir / "PRESCRIPTIONS.csv")

    rx_by_ndc = {}
    for r in rx_rows:
        a = rx_by_ndc.setdefault(r["NDC"], {"prescriptions": 0, "units": 0, "refills": 0,
                                            "status": {}})
        a["prescriptions"] += 1
        a["units"] += int(r["qty"] or 0)
        a["refills"] += int(r["refills"] or 0)
        st = r["status"] or "not recorded"
        a["status"][st] = a["status"].get(st, 0) + 1
    blank = sum(1 for r in rx_rows if not r["status"])
    if blank:
        log.append(f"PRESCRIPTIONS: {blank} rows with blank status kept as 'not recorded'")

    items = []
    for r in _read(raw_dir / "DRUGS.csv"):
        raw_generic = r["genericName"].lower()
        generic, why = GENERIC_FIXES.get(raw_generic, (raw_generic, None))
        if why:
            log.append(f"DRUGS NDC {r['NDC']}: generic '{raw_generic}' -> '{generic}' ({why})")
        exp = _expiry(r["expDate"])
        days = (exp - now).days
        status = "expired" if days < 0 else ("expiring within 90 days" if days <= 90
                                             else "in date")
        buy, sell = float(r["purchasePrice"]), float(r["sellPrice"])
        sup = suppliers.get(r["supID"], {})
        slug = _link(generic, kb_names)
        items.append({
            "ndc": r["NDC"], "brand": r["brandName"], "generic": generic,
            "generic_raw": raw_generic, "strength_mg": int(r["dosage"]),
            "expiry": exp.isoformat(), "expiry_status": status, "days_to_expiry": days,
            "purchase_price": buy, "selling_price": sell,
            "margin": round(sell - buy, 2), "margin_pct": round(100 * (sell - buy) / buy, 1),
            "supplier": sup.get("name", f"supplier {r['supID']}"),
            "supplier_phone": sup.get("phone", ""),
            "kb_slug": slug,
            "rx": rx_by_ndc.get(r["NDC"], {"prescriptions": 0, "units": 0, "refills": 0,
                                            "status": {}}),
        })
    unlinked = sorted({i["generic"] for i in items if not i["kb_slug"]})
    log.append(f"DRUGS: {len(items)} stock lines, {len({i['generic'] for i in items})} molecules; "
               f"linked to the clinical dataset: {len({i['generic'] for i in items}) - len(unlinked)}"
               f"; store-only (no clinical record): {', '.join(unlinked) or 'none'}")
    exp_n = sum(i["expiry_status"] == "expired" for i in items)
    log.append(f"DRUGS: {exp_n} of {len(items)} lines are past expiry as of {now.isoformat()}")
    orphan = [n for n in rx_by_ndc if n not in {i['ndc'] for i in items}]
    if orphan:
        log.append(f"PRESCRIPTIONS: NDCs with no stock line: {', '.join(orphan)}")
    log.append("PATIENT, DOCTOR and the patient/physician ids on prescriptions are NOT indexed "
               "(personal data); prescriptions are only used as per-product totals")

    store = {"as_of": now.isoformat(), "items": items,
             "suppliers": list(suppliers.values()), "insurance": insurance,
             "currency": "USD (as recorded in the store database)"}
    return store, log


def _money(x):
    return f"${x:.2f}"


def build_store_chunks(store, start_id, kb_by_slug):
    """One chunk per molecule, one per supplier, one for insurance plans."""
    chunks = []
    by_generic = {}
    for it in store["items"]:
        by_generic.setdefault(it["generic"], []).append(it)

    def add(slug, drug, text, extra_names, kind):
        header = f"Source: {SOURCE_LABEL} | Medicine: {drug} | Section: {SECTION}"
        chunks.append({
            "id": start_id + len(chunks), "source": "store", "store_kind": kind,
            "drug_id": None, "slug": slug, "drug": drug, "drug_class": "store record",
            "section": SECTION, "part": 1, "parts": 1, "text": text,
            "index_text": f"{header}\n{' / '.join(extra_names)}\n{text}",
            "brands": [], "aliases": extra_names, "treats": [], "rx": False, "schedule": "",
        })

    for generic, lines in sorted(by_generic.items()):
        slug = lines[0]["kb_slug"] or "store-" + re.sub(r"[^a-z0-9]+", "-", generic)
        name = kb_by_slug[lines[0]["kb_slug"]]["name"] if lines[0]["kb_slug"] else generic.title()
        brands = sorted({l["brand"] for l in lines})
        sents = [f"The store stocks {name} under the brand {', '.join(brands)} in "
                 f"{len(lines)} product line{'s' if len(lines) > 1 else ''}."]
        for l in sorted(lines, key=lambda x: x["strength_mg"]):
            rx = l["rx"]
            rx_txt = (f"{rx['prescriptions']} prescription{'s' if rx['prescriptions'] != 1 else ''} "
                      f"on record ({rx['units']} units, {rx['refills']} refills authorised)"
                      if rx["prescriptions"] else "no prescriptions on record")
            sents.append(
                f"{l['brand']} {l['strength_mg']} mg (NDC {l['ndc']}) is supplied by "
                f"{l['supplier']}, bought at {_money(l['purchase_price'])} and sold at "
                f"{_money(l['selling_price'])}, a margin of {_money(l['margin'])} "
                f"({l['margin_pct']}%).")
            sents.append(f"NDC {l['ndc']} expires on {l['expiry']} and is {l['expiry_status']} "
                         f"as of {store['as_of']}; it has {rx_txt}.")
        if not lines[0]["kb_slug"]:
            sents.append(f"{name} has no record in the clinical reference dataset, so only its "
                         f"store details are available.")
        add(slug, name, " ".join(sents), [generic, *brands, *(l['generic_raw'] for l in lines)],
            "inventory")

    for sup in store["suppliers"]:
        mine = [i for i in store["items"] if i["supplier"] == sup["name"]]
        prods = sorted({f"{i['brand']} ({i['generic']})" for i in mine})
        text = (f"{sup['name']} is a supplier to the store, located at {sup['address']}, phone "
                f"{sup['phone']}. It supplies {len(mine)} stock lines: {', '.join(prods)}.")
        add("store-supplier-" + sup["supID"], sup["name"], text, [sup["name"], "supplier"],
            "supplier")

    plans = "; ".join(f"{p['name']} ({p['phone']}) - co-pay: {p['coPay'].lower()}"
                      for p in store["insurance"])
    yes = [p["name"] for p in store["insurance"] if p["coPay"].lower() == "yes"]
    text = (f"The store accepts {len(store['insurance'])} insurance plans: {plans}. "
            f"Plans that charge a co-pay: {', '.join(yes) or 'none'}.")
    add("store-insurance", "Insurance plans", text, ["insurance", "copay", "co-pay"],
        "insurance")
    return chunks


def write_store(store, log, out_dir=None):
    out_dir = out_dir or config.STORE_DIR
    (out_dir / "store_clean.json").write_text(json.dumps(store, indent=1), encoding="utf-8")
    (out_dir / "store_report.txt").write_text(
        "Pharmacy store records - preprocessing report\n" + "=" * 50 + "\n"
        + "\n".join("- " + l for l in log) + "\n", encoding="utf-8")


def is_store_question(text_norm):
    return any(c in text_norm for c in STORE_CUES)


def store_names(store):
    """Every name a user might use for a store product -> its chunk slug."""
    out = {}
    for it in store["items"]:
        slug = it["kb_slug"] or "store-" + re.sub(r"[^a-z0-9]+", "-", it["generic"])
        for n in (it["generic"], it["generic_raw"], it["brand"]):
            out[n.lower()] = slug
    return out
