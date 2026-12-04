#!/usr/bin/env python3
"""Offline check of a complete, explicitly declared sitemap subset or site snapshot."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.canonicals, self.robots, self.generic_robots = [], [], []
        self.title, self.h1 = [], []
        self.in_head, self.title_open, self.h1_open = False, False, False
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        elif tag == "title" and self.in_head:
            self.title_open = True
        elif tag == "h1":
            self.h1_open = True
        elif tag == "link" and self.in_head and "canonical" in (a.get("rel") or "").lower().split():
            self.canonicals.append(a.get("href"))
        elif tag == "meta" and self.in_head and (a.get("name") or "").lower() in ("robots", "googlebot", "bingbot"):
            self.robots.append(a.get("content") or "")
            if (a.get("name") or "").lower() == "robots":
                self.generic_robots.append(a.get("content") or "")

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag == "title":
            self.title_open = False
        if tag == "h1":
            self.h1_open = False

    def handle_data(self, data):
        if self.title_open:
            self.title.append(data)
        if self.h1_open:
            self.h1.append(data)


def tokens(texts):
    return set(re.findall(r"[a-z][a-z0-9_-]*", " ".join(texts).lower()))


def verify(manifest):
    root = manifest.resolve().parent

    def local(name):
        p = (root / name).resolve()
        if not p.is_relative_to(root):
            raise ValueError("snapshot paths must stay in the manifest folder")
        return p.read_text(encoding="utf-8")

    plan = json.loads(manifest.read_text(encoding="utf-8"))
    origin = plan["origin"]
    parts = urlsplit(origin)
    if parts.scheme != "https" or not parts.hostname or parts.username is not None or origin != f"https://{parts.netloc}":
        raise ValueError("origin must be an HTTPS origin with no path or credentials")
    errors = []
    sitemap = ET.fromstring(local(plan["sitemap"]))
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    if sitemap.tag != ns + "urlset":
        raise ValueError("expected a sitemap urlset, not a sitemap index")
    urls = [(n.text or "").strip() for n in sitemap.findall(f"{ns}url/{ns}loc")]
    urlset = set(urls)
    if len(urls) != len(urlset):
        errors.append("duplicate sitemap URLs")
    seen, wanted = set(), set()

    for route in plan["routes"]:
        url, policy, status = (route[key] for key in ("url", "policy", "status"))
        u = urlsplit(url)
        if (u.scheme, u.netloc) != (parts.scheme, parts.netloc) or u.fragment or not u.path:
            errors.append(f"{url}: expected an absolute same-origin URL without a fragment")
        if url in seen:
            errors.append(f"{url}: duplicate manifest route")
        seen.add(url)
        headers = {k.lower(): v for k, v in route.get("headers", {}).items()}
        doc = Document(local(route["html"])) if "html" in route else Document("")
        directives = tokens(doc.robots + [headers.get("x-robots-tag", "")])
        link_header = headers.get("link", "").lower()
        checks = []
        if policy == "index":
            wanted.add(url)
            checks = [
                (status == 200, "index route must be HTTP 200"),
                (bool("".join(doc.title).strip()) and bool("".join(doc.h1).strip()), "missing initial title or H1 text"),
                (doc.canonicals == [url], "expected one self-canonical in head"),
                (not ({"noindex", "none"} & directives), "exclusion directive on an index route"),
                (not re.search(r'rel\s*=\s*["]?\s*canonical\b', link_header), "additional header canonical; verify alignment separately"),
            ]
        elif policy == "noindex":
            # Only generic directives count as evidence here; audit bot-specific policy separately.
            generic = [headers.get("x-robots-tag", "")]
            generic = [part for part in generic if ":" not in part]
            checks = [(status == 200, "noindex route must be HTTP 200"),
                      (bool({"noindex", "none"} & tokens(doc.generic_robots + generic)), "no generic noindex directive found")]
        elif policy == "auth":
            login = route.get("login_url")
            checks = [
                (status in (401, 403) or bool(status in (302, 303, 307) and login and headers.get("location") and urljoin(url, headers["location"]) == login), "expected status 401/403 or explicit login redirect"),
                ("html" not in route, "do not include a protected response body in a snapshot"),
            ]
        elif policy == "gone":
            checks = [(status in (404, 410), "removed route must be HTTP 404 or 410")]
        elif policy == "redirect":
            target = route.get("target")
            checks = [(status in (301, 308), "expected a permanent redirect"),
                      (bool(target and headers.get("location") and urljoin(url, headers["location"]) == target and target != url), "wrong permanent redirect target")]
        else:
            errors.append(f"{url}: unknown policy")
        errors.extend(f"{url}: {message}" for ok, message in checks if not ok)

    errors.extend(f"{url}: missing from sitemap" for url in sorted(wanted - urlset))
    errors.extend(f"{url}: unexpected or nonindexable sitemap entry" for url in sorted(urlset - wanted))
    return errors, len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        errors, count = verify(args.manifest)
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
        print(f"Invalid snapshot: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(f"FAIL: {err}" for err in errors), file=sys.stderr)
        return 1
    print(f"PASS: {count} declared route contracts and exact canonical sitemap membership (offline artifacts only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
