#!/usr/bin/env python3
"""Unit tests for sitemap / URL helpers (no DB)."""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from lireate_fast_indexing import (  # noqa: E402
    _sitemap_index_enabled,
    build_sitemap_xml,
    load_sitemap_static_config,
    normalize_article_url,
)


class TestFastIndexing(unittest.TestCase):
    def test_normalize_trailing_slash(self):
        site = "https://example.test"
        self.assertEqual(
            normalize_article_url(site, "https://example.test/foo"),
            "https://example.test/foo/",
        )
        self.assertEqual(
            normalize_article_url(site, "/bar"),
            "https://example.test/bar/",
        )

    def test_sitemap_index_disabled_by_default(self):
        cfg = load_sitemap_static_config()
        self.assertFalse(_sitemap_index_enabled(cfg))

    def test_sitemap_xml_shape(self):
        xml = build_sitemap_xml(
            "https://example.test",
            [{"seo_url": "test_slug", "datetime": 1700000000}],
        )
        self.assertIn('<?xml version="1.0"', xml)
        self.assertIn("<loc>https://example.test/</loc>", xml)
        self.assertIn("<loc>https://example.test/news</loc>", xml)
        self.assertIn("<loc>https://example.test/test_slug/</loc>", xml)
        self.assertIn("<lastmod>", xml)
        self.assertNotIn("librend.ru", xml)


class TestSitemapIndexCron(unittest.TestCase):
    """Blog cron must keep /sitemap.xml as sitemapindex with 6 child maps."""

    def _office(self, tmp, enabled=True):
        import json
        data = Path(tmp) / "data"
        data.mkdir()
        (data / "lireate-sitemap-static.json").write_text(json.dumps({
            "paths": [{"path": "/"}, {"path": "/news", "lastmod_source": "articles_max"}],
            "sitemap_index": {"enabled": enabled, "child_maps": [
                "sitemap-services.xml", "sitemap-articles.xml", "sitemap-mktu.xml",
                "sitemap-tools.xml", "sitemap-portfolio.xml", "sitemap-pages.xml"]},
        }), encoding="utf-8")

    def test_office_repo_config_enables_index(self):
        import os
        import tempfile
        from lireate_fast_indexing import resolve_sitemap_static_json
        old = {k: os.environ.get(k) for k in ("LIREATE_OFFICE_REPO", "LIREATE_SITEMAP_STATIC_JSON")}
        try:
            with tempfile.TemporaryDirectory() as tmp:
                self._office(tmp)
                os.environ.pop("LIREATE_SITEMAP_STATIC_JSON", None)
                os.environ["LIREATE_OFFICE_REPO"] = tmp
                self.assertTrue(_sitemap_index_enabled(load_sitemap_static_config()))
                os.environ.pop("LIREATE_OFFICE_REPO", None)
                self.assertEqual(resolve_sitemap_static_json().name, "lireate-sitemap-static.json")
                self.assertFalse(_sitemap_index_enabled(load_sitemap_static_config()))
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    def test_bundle_index_lists_six_articles_map(self):
        import re
        from lireate_sitemap_index_lib import build_sitemap_bundle
        cfg = {"paths": [{"path": "/news"}], "sitemap_index": {"enabled": True, "child_maps": [
            "sitemap-services.xml", "sitemap-blog.xml", "sitemap-mktu.xml",
            "sitemap-tools.xml", "sitemap-portfolio.xml", "sitemap-pages.xml"]}}
        b = build_sitemap_bundle("https://lireate.ru", [{"seo_url": "a_1", "datetime": 1700000000}], cfg)
        locs = re.findall(r"<loc>([^<]+)</loc>", b["sitemap.xml"])
        self.assertIn("<sitemapindex", b["sitemap.xml"])
        self.assertEqual(len(locs), 6)
        self.assertIn("https://lireate.ru/sitemap-articles.xml", locs)
        self.assertNotIn("sitemap-blog.xml", b["sitemap.xml"])
        self.assertIn("https://lireate.ru/a_1/", b["sitemap-articles.xml"])
        self.assertNotIn("lireate.com", b["sitemap.xml"])

    def test_existing_child_maps_preserved(self):
        import tempfile
        from lireate_fast_indexing import select_index_writes
        bundle = {n: "x" for n in ("sitemap.xml", "sitemap-articles.xml", "sitemap-services.xml",
                                   "sitemap-mktu.xml", "sitemap-tools.xml", "sitemap-portfolio.xml",
                                   "sitemap-pages.xml")}
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "sitemap-services.xml").write_text("seo", encoding="utf-8")
            out = select_index_writes(tmp, bundle)
        self.assertNotIn("sitemap-services.xml", out)
        self.assertIn("sitemap.xml", out)
        self.assertIn("sitemap-articles.xml", out)
        self.assertIn("sitemap-tools.xml", out)

    def test_articles_union_keeps_existing_urls(self):
        import tempfile
        from lireate_fast_indexing import merge_existing_articles
        old_xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                   '  <url>\n    <loc>https://lireate.ru/a_1/</loc>\n  </url>\n'
                   '  <url>\n    <loc>https://lireate.ru/partners</loc>\n  </url>\n'
                   '  <url>\n    <loc>https://lireate.com/x/</loc>\n  </url>\n</urlset>\n')
        new_xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                   '  <url>\n    <loc>https://lireate.ru/a_1/</loc>\n  </url>\n'
                   '  <url>\n    <loc>https://lireate.ru/a_2/</loc>\n  </url>\n</urlset>\n')
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "sitemap-articles.xml").write_text(old_xml, encoding="utf-8")
            out = merge_existing_articles(tmp, {"sitemap-articles.xml": new_xml}, "https://lireate.ru")
        res = out["sitemap-articles.xml"]
        self.assertIn("https://lireate.ru/partners<", res)
        self.assertIn("https://lireate.ru/a_2/", res)
        self.assertEqual(res.count("<loc>https://lireate.ru/a_1/</loc>"), 1)
        self.assertNotIn("lireate.com", res)
        import xml.etree.ElementTree as ET
        ET.fromstring(res)


if __name__ == "__main__":
    unittest.main()
