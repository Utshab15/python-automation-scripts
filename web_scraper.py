"""
Web Scraper - grab the title and links of a page (stdlib only).

Usage:
    python web_scraper.py https://example.com
"""

import sys
from html.parser import HTMLParser
from urllib.request import Request, urlopen


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.links = []
        self._in_title = False
        self._href = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self._in_title = True
        if tag == "a" and attrs.get("href"):
            self._href = attrs["href"]

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "a":
            self._href = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._href:
            self.links.append((self._href, data.strip()))


def scrape(url: str):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (learning scraper)"})
    with urlopen(req, timeout=15) as res:
        html = res.read().decode("utf-8", errors="replace")
    parser = PageParser()
    parser.feed(html)
    return parser.title.strip(), parser.links


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    title, links = scrape(sys.argv[1])
    print(f"Title: {title or '(none)'}\n")
    for href, text in links[:30]:
        print(f"- {text or '(no text)'}  ->  {href}")
    print(f"\n{len(links)} links found")
