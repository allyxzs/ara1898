import argparse, json, sys
from .core import analyze, chart_svg
from .server import serve

TITLES = {"en": "ARA 1898 — Travel Glossary Trilingual (demo, 2026-12-18)",
          "pt": "ARA 1898 — Glossário de Viagem Trilíngue (demo, 2026-12-18)",
          "es": "ARA 1898 — Glosario de Viaje Trilingüe (demo, 2026-12-18)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for e in summary["entries"]:
        print(f"- [{e['category']:<10}] EN {e.get('en','—'):<22} PT {e.get('pt','—'):<24} ES {e.get('es','—')}")
    cats = " · ".join(f"{k} {v}" for k, v in summary["categories"].items())
    print(f"{summary['count']}/{summary['total']} terms · {cats} · missing {summary['missing']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1898 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1898")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "search", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--category", default="")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(), a.lang); return 0
        if a.cmd == "search":
            if not a.arg:
                print("usage: ara1898 search exemplo/glossary.json [query]", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            entries = data["entries"] if isinstance(data, dict) else data
            show(analyze(entries, a.query, a.category), a.lang); return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except Exception as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
