from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.local: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]):
        for key, value in attrs:
            if key in ("src", "srcset", "href") and value and value.startswith("./"):
                self.local.add(value)


class ProfileTests(TestCase):
    def test_logos(self):
        for mode in ("light", "dark"):
            root = ElementTree.parse(f"docs/assets/logo-{mode}.svg").getroot()
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertIn("viewBox", root.attrib)

    def test_links(self):
        parser = Assets()
        parser.feed(Path("README.md").read_text())
        for mode in ("light", "dark"):
            self.assertIn(f"./docs/assets/logo-{mode}.svg", parser.local)
        for name in parser.local:
            self.assertTrue(Path(name).is_file(), name)
