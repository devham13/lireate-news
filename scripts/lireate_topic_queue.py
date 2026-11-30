"""Lireate topic queue helpers (Python 3.6+ compatible, used on REG.RU hosting too).

Rules:
- Topic cards live in memory/topics/blog-topics.md as `## Lxx — title` with `- **status:** new|written|published`.
- Next topic = first card with status `new` whose id has no folder in memory/blog/articles/.
- Never rewrite an existing article. No topic -> NO_NEW_TOPIC.
- Publish candidates = L* article folders not yet published (state file / result json / ALWAYS_PUBLISHED).
"""
import json
import re
from pathlib import Path

ALWAYS_PUBLISHED = {"L01"}
# Sample/test dirs are skipped via meta["sample"] is True.
# Do not place samples in memory/blog/articles/. Hosting publishes only from main.
# There is no numeric Lxx cap: L90+ are real queue articles.
PUBLISHED_VERDICTS = ("published", "already_published")
CARD_RE = re.compile(r"^##\s+(L\d+)\s+—[^\n]*\n(.*?)(?=^---|^##\s|\Z)", re.DOTALL | re.MULTILINE)
STATUS_RE = re.compile(r"\*\*status:\*\*\s*([a-z_]+)", re.I)
CAT_ID_RE = re.compile(r"\*\*lireate_category_id:\*\*\s*(\d+)", re.I)
CAT_NAME_RE = re.compile(r"\*\*lireate_category_name:\*\*\s*(.+)", re.I)


def _num(topic_id):
    m = re.match(r"L(\d+)", topic_id or "")
    return int(m.group(1)) if m else -1


def article_dirs(root):
    base = Path(root) / "memory/blog/articles"
    if not base.is_dir():
        return {}
    out = {}
    for p in base.iterdir():
        m = re.match(r"^(L\d+)-", p.name)
        if p.is_dir() and m:
            out[m.group(1)] = p
    return out


def _card_body(root, topic_id):
    path = Path(root) / "memory/topics/blog-topics.md"
    if not path.is_file():
        return None
    want = (topic_id or "").strip().upper()
    for m in CARD_RE.finditer(path.read_text(encoding="utf-8")):
        if m.group(1).upper() == want:
            return m.group(2)
    return None


def topic_card_lireate_category(root, topic_id):
    """Return lireate_category_id/name from a topic card, or None."""
    body = _card_body(root, topic_id)
    if not body:
        return None
    cid = CAT_ID_RE.search(body)
    cname = CAT_NAME_RE.search(body)
    if not cid:
        return None
    out = {"lireate_category_id": int(cid.group(1))}
    if cname:
        out["lireate_category_name"] = cname.group(1).strip()
    return out


def merge_lireate_category_from_topic_card(root, meta):
    """Fill lireate_category_* in meta from blog-topics card when missing."""
    meta = dict(meta or {})
    if meta.get("lireate_category_id") is not None:
        return meta
    tid = (meta.get("topic_id") or "").strip()
    if not tid:
        return meta
    card = topic_card_lireate_category(root, tid)
    if not card:
        return meta
    meta.setdefault("lireate_category_id", card["lireate_category_id"])
    if card.get("lireate_category_name"):
        meta.setdefault("lireate_category_name", card["lireate_category_name"])
    return meta


def topic_cards(root):
    path = Path(root) / "memory/topics/blog-topics.md"
    if not path.is_file():
        return []
    cards = []
    for m in CARD_RE.finditer(path.read_text(encoding="utf-8")):
        st = STATUS_RE.search(m.group(2))
        cards.append({"id": m.group(1), "status": (st.group(1).lower() if st else "unknown")})
    return cards


def next_new_topic(root):
    dirs = article_dirs(root)
    for c in topic_cards(root):
        if c["status"] == "new" and c["id"] not in dirs and c["id"] not in ALWAYS_PUBLISHED:
            return c["id"]
    return None


def _load_article_meta(article_dir):
    try:
        return json.loads((article_dir / "article.meta.json").read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return {}


def is_auto_publish_article(topic_id, article_dir):
    """False for sample meta, invalid Lxx, or meta.topic_id mismatch."""
    tid = (topic_id or "").strip().upper()
    n = _num(tid)
    if n < 1:
        return False
    meta = _load_article_meta(article_dir)
    if meta.get("sample") is True:
        return False
    meta_tid = (meta.get("topic_id") or "").strip().upper()
    if meta_tid:
        mn = _num(meta_tid)
        if meta_tid != tid or mn < 1:
            return False
    return True


def _add_topic_id(done, value):
    m = re.match(r"^(L\d+)", str(value or "").strip().upper())
    if m and _num(m.group(1)) >= 1:
        done.add(m.group(1))


def _walk_published_state(obj, done, scan_keys=False):
    """Collect topic_id values; optionally also Lxx keys (hosting workaround)."""
    if isinstance(obj, dict):
        if "topic_id" in obj:
            _add_topic_id(done, obj.get("topic_id"))
        if scan_keys:
            for k in obj.keys():
                _add_topic_id(done, k)
        for v in obj.values():
            # Nested records (state["articles"][slug]) still expose topic_id;
            # Lxx keys are only trusted at the top level of the state file.
            _walk_published_state(v, done, scan_keys=False)
    elif isinstance(obj, list):
        for it in obj:
            _walk_published_state(it, done, scan_keys=False)


def published_ids(state_file, dirs):
    done = set(ALWAYS_PUBLISHED)
    try:
        data = json.loads(Path(state_file).read_text(encoding="utf-8"))
        _walk_published_state(data, done, scan_keys=isinstance(data, dict))
    except (OSError, ValueError):
        pass
    for tid, d in dirs.items():
        res = d / "lireate-publish-result.json"
        try:
            verdict = json.loads(res.read_text(encoding="utf-8")).get("verdict")
            if verdict in PUBLISHED_VERDICTS:
                done.add(tid)
        except (OSError, ValueError):
            pass
    return done


def next_unpublished_article(root, state_file):
    """Newest (highest Lxx) article folder with article.html+meta that is not published."""
    dirs = article_dirs(root)
    done = published_ids(state_file, dirs)
    ready = [
        (tid, d)
        for tid, d in dirs.items()
        if tid not in done
        and (d / "article.html").is_file()
        and (d / "article.meta.json").is_file()
        and is_auto_publish_article(tid, d)
    ]
    if not ready:
        return None
    ready.sort(key=lambda x: _num(x[0]))
    return ready[-1][1]


if __name__ == "__main__":
    import sys
    root = Path(__file__).resolve().parents[1]
    t = next_new_topic(root)
    print("LIREATE_NEXT_TOPIC_ID=" + t if t else "NO_NEW_TOPIC")
    sys.exit(0)
