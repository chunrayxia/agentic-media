"""Prevent stale browser previews after changes to the kit or runtime."""
import unittest
from zipfile import ZipFile

from scripts.build_book import build
from scripts.compile_packet import ROOT


class BrowserBook(unittest.TestCase):
    def test_published_book(self):
        page = (ROOT / "docs/index.html").read_text(encoding="utf8")
        self.assertNotIn("AMO_DATA_PLACEHOLDER", page)
        self.assertEqual(page, build(), "Run python -m scripts.build_book")
        with ZipFile(ROOT / "book/Agentic-Book.zip") as archive:
            self.assertEqual(archive.namelist(), ["Agentic-Book.html"])
            self.assertEqual(archive.read("Agentic-Book.html").decode(), page)
