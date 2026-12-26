import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GO_IMPORT = "dipasquale.dev/AoC git https://github.com/Nooby/AoC26"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.text = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)

    def attributes(self, tag, name):
        return [attrs[name] for kind, attrs in self.tags if kind == tag and name in attrs]

    def meta(self, name):
        return [
            attrs.get("content")
            for kind, attrs in self.tags
            if kind == "meta" and attrs.get("name") == name
        ]


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.sites = {}
        for prefix in ("", "preview/"):
            destination = Path(cls.temp.name) / (prefix or "root")
            subprocess.run(
                [
                    "hugo",
                    "--destination",
                    str(destination),
                    "--baseURL",
                    f"https://example.org/{prefix}",
                    "--minify",
                ],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            )
            cls.sites[prefix] = destination

    def test_homepage_content_and_navigation(self):
        for prefix, destination in self.sites.items():
            with self.subTest(prefix=prefix):
                page = Page(destination / "index.html")
                text = " ".join(page.text)
                self.assertIn("Senior Software Developer · Trade Republic Bank", text)
                self.assertIn("Aug 2024 — Dec 2024", text)
                self.assertIn("settlement instructions", text)
                self.assertIn("Börse Stuttgart Digital", text)
                self.assertIn("BSc Computing and IT (in Progress)", text)
                self.assertIn("The Open University", text)
                self.assertIn("Python, Go, C#", text)
                self.assertIn("Kotlin", text)
                self.assertIn("German (native), English (fluent)", text)
                self.assertNotIn("Clojure", text)
                ids = page.attributes("section", "id")
                links = page.attributes("a", "href")
                for section in ("about", "experience", "skills", "education", "contact"):
                    self.assertIn(section, ids)
                    self.assertIn(f"/{prefix}#{section}", links)
                self.assertIn(f"/{prefix}docs/CV_EN.pdf", links)
                self.assertIn(f"/{prefix}media/Photo_Portrait.jpg", page.attributes("img", "src"))
                self.assertEqual([], page.meta("go-import"))

    def test_project_and_not_found_pages(self):
        for prefix, destination in self.sites.items():
            with self.subTest(prefix=prefix):
                project = Page(destination / "AoC" / "index.html")
                not_found = Page(destination / "404.html")
                self.assertEqual(["Go solutions to Advent of Code puzzles."], project.meta("description"))
                self.assertEqual([GO_IMPORT], project.meta("go-import"))
                self.assertEqual([GO_IMPORT], not_found.meta("go-import"))
                self.assertIn("https://github.com/Nooby/AoC26", project.attributes("a", "href"))
                self.assertIn("https://github.com/Nooby/AoC26#readme", project.attributes("a", "href"))
                self.assertIn("dipasquale.dev/AoC/grid", " ".join(project.text))
                self.assertIn(f"/{prefix}", not_found.attributes("a", "href"))
                self.assertIn("Page not found", " ".join(not_found.text))

    def test_static_assets_and_shared_layout(self):
        for prefix, destination in self.sites.items():
            with self.subTest(prefix=prefix):
                for path in ("index.html", "AoC/index.html", "404.html"):
                    page = Page(destination / path)
                    self.assertIn(f"/{prefix}media/portfolio.css", page.attributes("link", "href"))
                    self.assertTrue(any("G-NF0JK631QR" in src for src in page.attributes("script", "src")))
                for path in ("docs/CV_EN.pdf", "media/Photo_Portrait.jpg", "media/portfolio.css"):
                    self.assertTrue((destination / path).is_file(), path)
                self.assertEqual("dipasquale.dev", (destination / "CNAME").read_text().strip())
                styles = (destination / "media/portfolio.css").read_text()
                self.assertIn("@media (max-width: 700px)", styles)
                self.assertIn("@media (prefers-reduced-motion: reduce)", styles)


if __name__ == "__main__":
    unittest.main()
