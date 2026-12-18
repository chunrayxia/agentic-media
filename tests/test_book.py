"""Prevent stale browser previews after changes to the kit or runtime."""
import unittest

from scripts.build_book import build
from scripts.compile_packet import ROOT


class BrowserBook(unittest.TestCase):
    def test_published_book(self):
        page = (ROOT / "docs/index.html").read_text(encoding="utf8")
        self.assertNotIn("AMO_DATA_PLACEHOLDER", page)
        self.assertEqual(page, build(), "Run python -m scripts.build_book")
