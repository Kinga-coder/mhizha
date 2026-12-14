"""Check founder artwork custody and the static design proof."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import unittest
from xml.etree import ElementTree

BRAND = Path(__file__).resolve().parents[1] / "branding"


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.items.append(dict(attrs))


class BrandTests(unittest.TestCase):
    def test_original(self):
        raw = (BRAND / "Mhizha-logo.svg").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "3aebe9ff55aba1cc7bdfe6213e3c97dc04d11dc95d11383270e86514386e7301")
        root = ElementTree.fromstring(raw)
        self.assertEqual(root.get("viewBox"), "0 0 879 996")
        self.assertEqual({p.get("fill") for p in root.findall("{*}path")},
                         {"#542709", "#BB6112"})

    def test_specimen(self):
        parser = Images()
        parser.feed((BRAND / "specimen.html").read_text())
        self.assertEqual(parser.items, [dict(src="Mhizha-logo.svg", alt="Mhizha",
                                             width="879", height="996")] * 2)
