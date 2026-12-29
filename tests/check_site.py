from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.has_viewport = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag in {"a", "link"} and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "meta" and attrs.get("name", "").lower() == "viewport":
            self.has_viewport = True


class StaticSiteChecks(unittest.TestCase):
    def test_card_links_to_archive_and_archive_links_to_each_chapter(self):
        card = PageParser()
        card.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertIn("lore/", card.links, "The business card must link to the lore archive")

        archive = PageParser()
        archive.feed((ROOT / "lore/index.html").read_text(encoding="utf-8"))
        linked_chapters = {
            (ROOT / "lore" / unquote(urlsplit(href).path)).resolve()
            for href in archive.links
            if urlsplit(href).path.startswith("chapters/")
        }
        chapter_pages = set((ROOT / "lore/chapters").glob("*.html"))
        self.assertEqual(linked_chapters, chapter_pages)

    def test_internal_links_resolve_and_fragments_exist(self):
        pages = sorted(ROOT.rglob("*.html"))
        self.assertGreaterEqual(len(pages), 5, "Expected the card, archive, and three chapter pages")
        parsed = {}
        for page in pages:
            parser = PageParser()
            parser.feed(page.read_text(encoding="utf-8"))
            parsed[page] = parser

        for page, parser in parsed.items():
            for href in parser.links:
                target = urlsplit(href)
                if target.scheme or target.netloc or not target.path:
                    continue
                path = (page.parent / unquote(target.path)).resolve()
                if path.is_dir():
                    path /= "index.html"
                with self.subTest(page=page.relative_to(ROOT), href=href):
                    self.assertTrue(path.is_file(), f"Missing linked file: {href}")
                    if target.fragment and path in parsed:
                        self.assertIn(unquote(target.fragment), parsed[path].ids, f"Missing fragment: {href}")

    def test_every_page_has_mobile_viewport(self):
        for page in ROOT.rglob("*.html"):
            with self.subTest(page=page.relative_to(ROOT)):
                parser = PageParser()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertTrue(parser.has_viewport, "Page must declare a responsive viewport")

    def test_every_chapter_has_desktop_and_mobile_layout_rules(self):
        stylesheet = (ROOT / "lore/chapters/chapter.css").read_text(encoding="utf-8")
        self.assertIn(".shell { width: min(860px, calc(100% - 32px))", stylesheet)
        self.assertIn("@media (max-width: 600px)", stylesheet)


if __name__ == "__main__":
    unittest.main()
