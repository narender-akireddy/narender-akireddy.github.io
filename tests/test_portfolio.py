"""Dependency-free structure checks for the static portfolio."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]

class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.assets = []
        self.h1_count = 0
        self.sections = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") in ("stylesheet", "icon"):
            self.assets.append(attrs["href"])
        if tag == "section":
            self.sections.append(attrs.get("id"))

class PortfolioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PortfolioParser()
        cls.parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))

    def test_page_structure(self):
        self.assertEqual(self.parser.h1_count, 1)
        self.assertTrue({"top", "experience", "projects", "skills", "contact"} <= set(self.parser.sections))
        self.assertFalse([key for key, count in Counter(self.parser.ids).items() if count > 1])

    def test_navigation_targets(self):
        for link in self.parser.links:
            if link.startswith("#"):
                self.assertIn(link[1:], self.parser.ids, link)

    def test_local_assets(self):
        self.assertIn("styles.css", self.parser.assets)
        for asset in self.parser.assets:
            self.assertFalse(urlsplit(asset).scheme)
            self.assertTrue((ROOT / asset).is_file(), asset)

    def test_public_project_links(self):
        prefix = "https://github.com/narender-akireddy/"
        projects = {
            "ai-infrastructure-lab", "ai-fastapi-docker-k8s",
            "aws-ai-infrastructure-terraform", "gpu-llm-inference-vllm",
            "ai-infrastructure-monitoring", "production-ai-platform",
            "installment-service", "aws-roadmap",
        }
        self.assertTrue({prefix + project for project in projects} <= set(self.parser.links))
        for link in self.parser.links:
            if not link.startswith("#"):
                self.assertEqual(urlsplit(link).hostname, "github.com")
                self.assertEqual(urlsplit(link).scheme, "https")

if __name__ == "__main__":
    unittest.main()
