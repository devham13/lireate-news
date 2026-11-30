#!/usr/bin/env python3
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from lireate_topic_queue import (  # noqa: E402
    is_auto_publish_article,
    next_unpublished_article,
    published_ids,
)


def _write_article(root, topic_id, slug=None, sample=False, meta_topic_id=None, verdict=None):
    slug = slug or (topic_id.lower() + "-x")
    d = root / "memory/blog/articles" / (topic_id + "-" + slug)
    d.mkdir(parents=True)
    (d / "article.html").write_text("<p>x</p>", encoding="utf-8")
    meta = {"topic_id": topic_id if meta_topic_id is None else meta_topic_id}
    if sample:
        meta["sample"] = True
    (d / "article.meta.json").write_text(json.dumps(meta), encoding="utf-8")
    if verdict is not None:
        (d / "lireate-publish-result.json").write_text(
            json.dumps({"verdict": verdict, "topic_id": topic_id}),
            encoding="utf-8",
        )
    return d


class TestTopicQueue(unittest.TestCase):
    def test_sample_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            l99 = _write_article(root, "L99", sample=True)
            self.assertFalse(is_auto_publish_article("L99", l99))
            state = root / "state.json"
            state.write_text("{}", encoding="utf-8")
            self.assertIsNone(next_unpublished_article(root, state))

    def test_l06_ok(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            l06 = _write_article(root, "L06")
            self.assertTrue(is_auto_publish_article("L06", l06))

    def test_l92_and_l99_real_articles_ok(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            l92 = _write_article(root, "L92")
            l99 = _write_article(root, "L99")
            self.assertTrue(is_auto_publish_article("L92", l92))
            self.assertTrue(is_auto_publish_article("L99", l99))
            state = root / "state.json"
            state.write_text("{}", encoding="utf-8")
            nxt = next_unpublished_article(root, state)
            self.assertIsNotNone(nxt)
            self.assertEqual(nxt.name, "L99-" + "l99-x")

    def test_invalid_and_mismatch_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            l00 = _write_article(root, "L00")
            mismatch = _write_article(root, "L92", meta_topic_id="L91")
            self.assertFalse(is_auto_publish_article("L00", l00))
            self.assertFalse(is_auto_publish_article("L92", mismatch))

    def test_published_ids_reads_articles_topic_id(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            live = _write_article(root, "L67", slug="already-live")
            ready = _write_article(root, "L92")
            state = root / "state.json"
            state.write_text(
                json.dumps(
                    {
                        "articles": {
                            "already-live": {
                                "topic_id": "L67",
                                "url": "https://lireate.ru/already-live/",
                                "status": "published",
                            }
                        }
                    }
                ),
                encoding="utf-8",
            )
            dirs = {"L67": live, "L92": ready}
            done = published_ids(state, dirs)
            self.assertIn("L67", done)
            self.assertNotIn("L92", done)
            nxt = next_unpublished_article(root, state)
            self.assertIsNotNone(nxt)
            self.assertEqual(nxt.name, "L92-l92-x")

    def test_published_ids_already_published_verdict(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            live = _write_article(root, "L67", verdict="already_published")
            ready = _write_article(root, "L92")
            state = root / "state.json"
            state.write_text("{}", encoding="utf-8")
            done = published_ids(state, {"L67": live, "L92": ready})
            self.assertIn("L67", done)
            self.assertNotIn("L92", done)
            nxt = next_unpublished_article(root, state)
            self.assertIsNotNone(nxt)
            self.assertEqual(nxt.name, "L92-l92-x")

    def test_published_ids_top_level_lxx_keys(self):
        # Hosting workaround: top-level "Lxx" keys in published.json (outside git).
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            live = _write_article(root, "L90")
            ready = _write_article(root, "L92")
            state = root / "state.json"
            state.write_text(
                json.dumps({"L90": {"url": "https://lireate.ru/l90/"}, "articles": {}}),
                encoding="utf-8",
            )
            done = published_ids(state, {"L90": live, "L92": ready})
            self.assertIn("L90", done)
            self.assertNotIn("L92", done)
            nxt = next_unpublished_article(root, state)
            self.assertIsNotNone(nxt)
            self.assertEqual(nxt.name, "L92-l92-x")

    def test_dry_run_verdict_not_counted(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            article = _write_article(root, "L92", verdict="dry_run")
            state = root / "state.json"
            state.write_text("{}", encoding="utf-8")
            done = published_ids(state, {"L92": article})
            self.assertNotIn("L92", done)
            nxt = next_unpublished_article(root, state)
            self.assertIsNotNone(nxt)
            self.assertEqual(nxt.name, "L92-l92-x")


if __name__ == "__main__":
    unittest.main()
