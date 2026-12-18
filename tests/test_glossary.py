import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from glossario_viagem.core import (DEMO_ENTRIES, analyze, category_counts,
                                   flashcard, missing_translations, normalize, search)
from glossario_viagem.server import make_server
from glossario_viagem.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestGlossary(unittest.TestCase):
    def test_demo_shape(self):
        s = analyze()
        self.assertEqual(s["total"], 18)
        self.assertEqual(s["count"], 18)
        self.assertEqual(s["missing"], 0)
        self.assertEqual(len(s["categories"]), 6)
    def test_accent_insensitive_search_all_languages(self):
        self.assertEqual(len(search(DEMO_ENTRIES, "passagem")), 1)
        self.assertEqual(len(search(DEMO_ENTRIES, "boleto")), 1)
        self.assertEqual(len(search(DEMO_ENTRIES, "farmacia")), 1)  # farmácia/farmacia
        self.assertEqual(normalize("Ônibus À"), "onibus a")
    def test_category_filter_and_counts(self):
        self.assertEqual(len(search(DEMO_ENTRIES, "", "food")), 3)
        self.assertEqual(category_counts(DEMO_ENTRIES)["transport"], 3)
    def test_missing_and_flashcard(self):
        entries = DEMO_ENTRIES + [{"en": "x", "pt": "", "es": "y", "category": "food"}]
        self.assertEqual(len(missing_translations(entries)), 1)
        self.assertEqual(flashcard(DEMO_ENTRIES, 7), flashcard(DEMO_ENTRIES, 7))
    def test_validation(self):
        with self.assertRaises(ValueError):
            analyze([])
    def test_page_trilingual(self):
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "ara1898-lang", "Travel Glossary", "Glossário de Viagem", "Glosario de Viaje"):
            self.assertIn(needle, PAGE)
        start = PAGE.index("const I18N=") + len("const I18N=")
        end = PAGE.index(";\nlet lang", start)
        dicts = json.loads(PAGE[start:end])
        self.assertEqual(sorted(dicts["en"]), sorted(dicts["pt"]))
        self.assertEqual(sorted(dicts["en"]), sorted(dicts["es"]))
    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
    def test_server_health_demo(self):
        server = make_server(0)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r)["porta"], 18980)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["total"], 18)
        finally:
            server.shutdown()

if __name__ == "__main__":
    unittest.main()
