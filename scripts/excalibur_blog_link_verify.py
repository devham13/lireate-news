#!/usr/bin/env python3
"""Verify hyperlinks in Excalibur article.html (HTTP HEAD/GET)."""
from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


class LinkExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        attr = {k: (v or "") for k, v in attrs}
        href = attr.get("href", "").strip()
        if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:"):
            return
        self.links.append({"href": href, "text_hint": ""})


def extract_links(html: str) -> list[str]:
    parser = LinkExtractor()
    parser.feed(html)
    seen: set[str] = set()
    out: list[str] = []
    for item in parser.links:
        href = item["href"]
        if href not in seen:
            seen.add(href)
            out.append(href)
    return out


def check_url(url: str, timeout: float, user_agent: str) -> dict[str, Any]:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": user_agent},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return {
                "url": url,
                "status": resp.status,
                "ok": 200 <= resp.status < 400,
                "method": "HEAD",
                "error": None,
            }
    except urllib.error.HTTPError as e:
        if e.code in (405, 501, 403):
            return _get_fallback(url, timeout, user_agent, ctx, str(e))
        return {
            "url": url,
            "status": e.code,
            "ok": False,
            "method": "HEAD",
            "error": str(e),
        }
    except Exception as e:  # noqa: BLE001
        return _get_fallback(url, timeout, user_agent, ctx, str(e))


def _get_fallback(
    url: str, timeout: float, user_agent: str, ctx: ssl.SSLContext, head_error: str
) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return {
                "url": url,
                "status": resp.status,
                "ok": 200 <= resp.status < 400,
                "method": "GET",
                "error": None if resp.status < 400 else head_error,
            }
    except urllib.error.HTTPError as e:
        return {
            "url": url,
            "status": e.code,
            "ok": False,
            "method": "GET",
            "error": str(e),
        }
    except Exception as e:  # noqa: BLE001
        return {
            "url": url,
            "status": None,
            "ok": False,
            "method": "GET",
            "error": str(e),
        }


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_repo_canonical_paths(root: Path) -> set[str]:
    paths: set[str] = set()
    articles = root / "memory" / "blog" / "articles"
    if not articles.is_dir():
        return paths
    for meta_path in articles.glob("*/article.meta.json"):
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        cp = (meta.get("canonical_path") or "").strip()
        if not cp:
            continue
        norm = cp if cp.startswith("/") else f"/{cp}"
        paths.add(norm.split("?")[0].rstrip("/"))
    return paths


def normalize_internal_href(href: str) -> str:
    rel = href if href.startswith("/") else f"/{href}"
    return rel.split("?")[0].rstrip("/")


def classify_link(href: str, site_base: str | None) -> str:
    if href.startswith("/"):
        return "internal_relative"
    parsed = urlparse(href)
    if not parsed.scheme:
        return "internal_relative"
    if site_base:
        base = urlparse(site_base if "://" in site_base else f"https://{site_base}")
        if parsed.netloc == base.netloc:
            return "internal_absolute"
    return "external"


def verify_article(
    html_path: Path,
    *,
    site_base: str | None = None,
    timeout: float = 15.0,
    skip_external: bool = False,
) -> dict[str, Any]:
    html = html_path.read_text(encoding="utf-8")
    privacy_violations: list[str] = []
    try:
        import sys

        _scripts = Path(__file__).resolve().parent
        if str(_scripts) not in sys.path:
            sys.path.insert(0, str(_scripts))
        from lireate_privacy_link_policy import audit_html

        privacy_violations = audit_html(html, source=str(html_path))
    except Exception as e:  # noqa: BLE001
        privacy_violations = [f"privacy link policy check failed: {e}"]
    links = extract_links(html)
    normalize_internal_path = None
    try:
        import sys as _sys

        _scripts = Path(__file__).resolve().parent
        if str(_scripts) not in _sys.path:
            _sys.path.insert(0, str(_scripts))
        from lireate_normalize_internal_links import normalize_path as normalize_internal_path
    except Exception:  # noqa: BLE001
        normalize_internal_path = None
    user_agent = "ExcaliburBlogLinkVerify/1.0"
    repo_canonicals = load_repo_canonical_paths(project_root())
    results: list[dict[str, Any]] = []
    for href in links:
        kind = classify_link(href, site_base)
        if skip_external and kind == "external":
            results.append(
                {
                    "url": href,
                    "kind": kind,
                    "status": None,
                    "ok": True,
                    "skipped": True,
                    "method": None,
                    "error": None,
                }
            )
            continue
        check_target = href
        if kind == "internal_relative" and site_base:
            base = site_base.rstrip("/")
            rel = href if href.startswith("/") else "/" + href
            check_target = f"{base}{rel}"
        elif kind == "internal_relative":
            results.append(
                {
                    "url": href,
                    "kind": kind,
                    "status": None,
                    "ok": True,
                    "skipped": True,
                    "method": None,
                    "error": "relative link; pass --site-base to verify",
                }
            )
            continue
        r = check_url(check_target, timeout, user_agent)
        if not r.get("ok") and kind == "internal_relative" and repo_canonicals:
            rel_norm = normalize_internal_href(href)
            if rel_norm in repo_canonicals:
                r["ok"] = True
                r["unpublished_in_repo"] = True
                r["status"] = r.get("status") or 404
                r["error"] = None
        if (
            not r.get("ok")
            and kind == "internal_relative"
            and normalize_internal_path is not None
        ):
            rel = href if href.startswith("/") else "/" + href
            alias = normalize_internal_path(rel)
            if alias != rel and site_base:
                base = site_base.rstrip("/")
                alias_url = f"{base}{alias}"
                alias_r = check_url(alias_url, timeout, user_agent)
                if alias_r.get("ok"):
                    r["ok"] = False
                    hint = f"live URL is {alias} (HTTP {alias_r.get('status')})"
                    r["error"] = f"{r.get('error') or 'failed'}; {hint}"
                    r["live_alias"] = alias
                    r["checked_alias_url"] = alias_url
        r["kind"] = kind
        r["skipped"] = False
        if kind == "internal_relative":
            rel_path = normalize_internal_href(href)
            r["url"] = rel_path
            r["checked_url"] = rel_path
        results.append(r)

    failed = [r for r in results if not r.get("ok")]
    policy_fail = bool(privacy_violations)
    return {
        "source": str(html_path).replace("\\", "/"),
        "total_links": len(results),
        "failed_count": len(failed),
        "privacy_policy_violations": privacy_violations,
        "verdict": "pass" if not failed and not policy_fail else "fail",
        "links": results,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify links in Excalibur article.html")
    ap.add_argument("html", type=Path, help="Path to article.html")
    ap.add_argument("-o", "--output", type=Path, help="Write link-verify.json")
    ap.add_argument("--site-base", type=str, default=None, help="e.g. https://example.com")
    ap.add_argument("--timeout", type=float, default=15.0)
    ap.add_argument("--skip-external", action="store_true")
    args = ap.parse_args()

    if not args.html.is_file():
        print(f"Not found: {args.html}", file=sys.stderr)
        return 2

    report = verify_article(
        args.html,
        site_base=args.site_base,
        timeout=args.timeout,
        skip_external=args.skip_external,
    )
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if report["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
