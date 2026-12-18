"""Travel glossary core: accent-insensitive trilingual search (EN/PT/ES)."""
import unicodedata

DEMO_ENTRIES = [{'en': 'ticket', 'pt': 'passagem', 'es': 'boleto', 'category': 'transport'}, {'en': 'bus station', 'pt': 'rodoviária', 'es': 'terminal de autobuses', 'category': 'transport'}, {'en': 'one-way', 'pt': 'só ida', 'es': 'solo ida', 'category': 'transport'}, {'en': 'check-in', 'pt': 'check-in', 'es': 'registro', 'category': 'lodging'}, {'en': 'single room', 'pt': 'quarto individual', 'es': 'habitación individual', 'category': 'lodging'}, {'en': 'breakfast included', 'pt': 'café da manhã incluso', 'es': 'desayuno incluido', 'category': 'lodging'}, {'en': 'bill, please', 'pt': 'a conta, por favor', 'es': 'la cuenta, por favor', 'category': 'food'}, {'en': 'without spicy', 'pt': 'sem pimenta', 'es': 'sin picante', 'category': 'food'}, {'en': 'tap water', 'pt': 'água da torneira', 'es': 'agua del grifo', 'category': 'food'}, {'en': 'straight ahead', 'pt': 'siga em frente', 'es': 'siga derecho', 'category': 'directions'}, {'en': 'turn left', 'pt': 'vire à esquerda', 'es': 'gire a la izquierda', 'category': 'directions'}, {'en': 'how far is it?', 'pt': 'qual a distância?', 'es': '¿a qué distancia está?', 'category': 'directions'}, {'en': 'exchange rate', 'pt': 'taxa de câmbio', 'es': 'tipo de cambio', 'category': 'money'}, {'en': 'cash', 'pt': 'dinheiro vivo', 'es': 'efectivo', 'category': 'money'}, {'en': 'receipt', 'pt': 'recibo', 'es': 'recibo', 'category': 'money'}, {'en': 'I need help', 'pt': 'preciso de ajuda', 'es': 'necesito ayuda', 'category': 'emergency'}, {'en': 'pharmacy', 'pt': 'farmácia', 'es': 'farmacia', 'category': 'emergency'}, {'en': 'lost passport', 'pt': 'passaporte perdido', 'es': 'pasaporte perdido', 'category': 'emergency'}]
LANGS = ("en", "pt", "es")

def normalize(text):
    decomposed = unicodedata.normalize("NFKD", str(text).lower())
    return "".join(c for c in decomposed if not unicodedata.combining(c)).strip()

def validate(entries):
    if not isinstance(entries, list) or not entries:
        raise ValueError("entries must be a non-empty list")
    for i, e in enumerate(entries):
        if not isinstance(e, dict) or not e.get("category"):
            raise ValueError(f"entry {i} needs a category")
    return entries

def category_counts(entries):
    counts = {}
    for e in entries:
        counts[e["category"]] = counts.get(e["category"], 0) + 1
    return dict(sorted(counts.items()))

def missing_translations(entries):
    return [e for e in entries if any(not str(e.get(lang, "")).strip() for lang in LANGS)]

def search(entries, query="", category=""):
    q = normalize(query)
    out = []
    for e in entries:
        if category and e["category"] != category:
            continue
        haystack = " ".join(normalize(e.get(lang, "")) for lang in LANGS)
        if q and q not in haystack:
            continue
        out.append(e)
    return out

def flashcard(entries, seed=7):
    """Deterministic drill card (same seed, same card)."""
    if not entries:
        raise ValueError("no entries")
    return entries[seed % len(entries)]

def analyze(entries=None, query="", category=""):
    entries = validate(DEMO_ENTRIES if entries is None else entries)
    found = search(entries, query, category)
    counts = category_counts(entries)
    missing = missing_translations(entries)
    return {
        "count": len(found), "total": len(entries),
        "categories": counts, "missing": len(missing),
        "flashcard": flashcard(entries),
        "stats": [
            {"k": "stat_terms", "v": str(len(found))},
            {"k": "stat_categories", "v": str(len(counts))},
            {"k": "stat_languages", "v": "3"},
            {"k": "stat_missing", "v": str(len(missing))},
        ],
        "cards": [{
            "title": e.get("en", "—"),
            "sub": f"PT {e.get('pt', '—')} · ES {e.get('es', '—')}",
            "badge": e["category"],
            "value": e.get("pt", "—"),
            "detail": f"EN {e.get('en', '—')} · PT {e.get('pt', '—')} · ES {e.get('es', '—')}",
        } for e in found],
        "entries": found,
    }

def chart_svg(entries=None):
    entries = DEMO_ENTRIES if entries is None else entries
    counts = category_counts(entries)
    mx = max(counts.values()) or 1
    rows = []
    for i, (cat, v) in enumerate(counts.items()):
        y = 70 + i * 44
        bw = int(560 * v / mx)
        rows.append(
            f'<text x="30" y="{y + 20}" font-size="16" fill="#e2e8f0">{cat}</text>'
            f'<rect x="300" y="{y}" width="{bw}" height="26" rx="13" fill="#38bdf8"/>'
            f'<text x="{312 + bw}" y="{y + 20}" font-size="16" font-weight="700" fill="#f8fafc">{v}</text>')
    h = 100 + len(counts) * 44
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{h}" viewBox="0 0 980 {h}">'
            f'<rect width="980" height="{h}" rx="24" fill="#0b1220"/>'
            f'<text x="30" y="44" font-size="24" font-weight="800" fill="#f8fafc">ARA 1898 · terms by category</text>'
            + "".join(rows) + "</svg>\n")
