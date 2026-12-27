# Cyberstorm007 | github.com/Cyberstorm007
"""Extract role mailboxes and contact pages from saved business HTML."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urljoin, unquote

ROLES = set("info hello sales support contact press media partnerships business office admin careers hr help service enquiries marketing team vendors procurement".split())
MAIL = re.compile(r"(?<![\w.%+@-])([a-z]+)@([a-z0-9-]+(?:\.[a-z0-9-]+)+)(?![\w@-])", re.I)
DOMAIN = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")


class Page(HTMLParser):
    def __init__(self, domain):
        super().__init__()
        self.domain = domain
        self.hidden = 0
        self.emails = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "template", "noscript"):
            self.hidden += 1
        if tag != "a" or self.hidden:
            return
        href = (dict(attrs).get("href") or "").strip()
        if href.lower().startswith("mailto:"):
            self.handle_data(unquote(href[7:].split("?")[0]))
            return
        try:
            url = urlsplit(urljoin(f"https://{self.domain}/", href))
            if (url.scheme in ("http", "https") and not url.username and
                    url.hostname in (self.domain, "www." + self.domain) and
                    re.fullmatch(r"/(?:[a-z]{2}(?:-[a-z]{2})?/)?(?:contact(?:-us)?|support|about|partnerships)/?", url.path, re.I)):
                self.links.add(url.path)
        except ValueError:
            return

    def handle_endtag(self, tag):
        if tag in ("script", "style", "template", "noscript") and self.hidden:
            self.hidden -= 1

    def handle_data(self, text):
        if self.hidden:
            return
        for role, host in MAIL.findall(text.lower()):
            if role in ROLES and host == self.domain:
                self.emails.add(role + "@" + host)


def discover(domain, pages, excluded=()):
    domain = domain.lower()
    if not DOMAIN.fullmatch(domain) or len(domain) > 253:
        raise ValueError("use a bare ASCII domain")
    denied = {value.strip().lower() for value in excluded}
    records = {}
    for i, html in enumerate(pages, 1):
        page = Page(domain)
        page.feed(html)
        page.close()
        for value in page.emails | page.links:
            if value.lower() not in denied and domain not in denied:
                records.setdefault(value, []).append(i)
    return [{"type": "path" if key.startswith("/") else "role_email",
             "value": key, "sources": records[key]} for key in sorted(records)]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("domain")
    cli.add_argument("files", nargs="+", type=Path)
    cli.add_argument("--exclude", type=Path)
    cli.add_argument("--counts-only", action="store_true")
    args = cli.parse_args()
    try:
        deny = args.exclude.read_text(encoding="utf-8").splitlines() if args.exclude else []
        pages = (path.read_text(encoding="utf-8") for path in args.files)
        result = discover(args.domain, pages, deny)
        if args.counts_only:
            result = {kind: sum(row["type"] == kind for row in result)
                      for kind in ("role_email", "path")}
        print(json.dumps(result, indent=2))
    except (ValueError, OSError) as error:
        cli.error(str(error))
