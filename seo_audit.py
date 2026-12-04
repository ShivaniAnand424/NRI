"""On-page SEO check for the NRIPMC website (no extra packages needed).

Run it from any folder:
    python seo_audit.py https://nripmc.com
    python seo_audit.py http://127.0.0.1:5000      (while Flask is running locally)
"""
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlparse

PAGES = ["/", "/our-services", "/about", "/properties/ongoing", "/properties/sold"]
HEAVY_IMAGE_KB = 300
HEADERS = {"User-Agent": "nripmc-seo-audit/1.0"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.meta = {}
        self.og = {}
        self.canonical = None
        self.h1 = []
        self.h2 = []
        self.images = []
        self.links = []
        self.has_jsonld = False
        self.main_words = 0
        self._in_title = False
        self._in_main = False
        self._skip = 0
        self._heading = None
        self._heading_text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            if a.get("name"):
                self.meta[a["name"].lower()] = a.get("content", "")
            if a.get("property"):
                self.og[a["property"].lower()] = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag in ("h1", "h2"):
            self._heading = tag
            self._heading_text = []
        elif tag == "img":
            self.images.append({"src": a.get("src"), "alt": a.get("alt"),
                                "width": a.get("width"), "height": a.get("height")})
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script":
            if a.get("type") == "application/ld+json":
                self.has_jsonld = True
            self._skip += 1
        elif tag == "style":
            self._skip += 1
        elif tag == "main":
            self._in_main = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("h1", "h2") and self._heading == tag:
            text = " ".join("".join(self._heading_text).split())
            (self.h1 if tag == "h1" else self.h2).append(text)
            self._heading = None
        elif tag in ("script", "style"):
            self._skip = max(0, self._skip - 1)
        elif tag == "main":
            self._in_main = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._heading:
            self._heading_text.append(data)
        if self._in_main and not self._skip:
            self.main_words += len(data.split())


def request(url, method="GET"):
    req = urllib.request.Request(url, headers=HEADERS, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            body = response.read() if method == "GET" else b""
            return response.status, response.geturl(), body, response.headers
    except urllib.error.HTTPError as error:
        return error.code, url, b"", error.headers
    except Exception as error:  # network problem
        return 0, url, b"", {"error": str(error)}


def audit_page(base, path, checked_links, checked_images):
    url = urljoin(base, path)
    status, final_url, body, _ = request(url)
    print(f"\n=== {url}  (status {status})")
    if status != 200:
        print("  FIX  The page did not load with status 200")
        return 1

    page = PageParser()
    page.feed(body.decode("utf-8", errors="replace"))
    issues = []

    title = " ".join(page.title.split())
    description = page.meta.get("description", "")
    print(f"  title ({len(title)}): {title}")
    print(f"  description ({len(description)}): {description[:110]}{'...' if len(description) > 110 else ''}")
    print(f"  H1: {page.h1}")
    print(f"  H2 count: {len(page.h2)}   words in main content: {page.main_words}")

    if not title:
        issues.append("Missing <title>")
    elif len(title) < 30 or len(title) > 60:
        issues.append(f"Title is {len(title)} characters; aim for 30 to 60")
    if not description:
        issues.append("Missing meta description")
    elif len(description) < 70 or len(description) > 160:
        issues.append(f"Description is {len(description)} characters; aim for 70 to 160")
    if len(page.h1) != 1:
        issues.append(f"Page has {len(page.h1)} H1 headings; it should have exactly 1")
    if not page.canonical:
        issues.append("Missing canonical link")
    elif page.canonical.rstrip("/") != urldefrag(final_url)[0].split("?")[0].rstrip("/"):
        issues.append(f"Canonical ({page.canonical}) differs from the page address")
    if "noindex" in page.meta.get("robots", ""):
        issues.append("Page is set to noindex")
    if page.main_words < 300 and path not in ("/properties/sold",):
        issues.append(f"Thin content: only {page.main_words} words in the main area")
    if not page.og.get("og:image"):
        issues.append("Missing og:image (link preview picture)")
    if not page.lang:
        issues.append("Missing lang attribute on <html>")
    if "viewport" not in page.meta:
        issues.append("Missing viewport meta tag")

    missing_alt = [i["src"] for i in page.images if i["alt"] is None]
    if missing_alt:
        issues.append(f"{len(missing_alt)} image(s) have no alt attribute: {missing_alt[:3]}")
    no_size = [i["src"] for i in page.images if not (i["width"] and i["height"])]
    if no_size:
        issues.append(f"{len(no_size)} image(s) have no width/height (can cause page jumps)")

    host = urlparse(base).netloc
    for src in {i["src"] for i in page.images if i["src"]}:
        full = urljoin(final_url, src)
        if full in checked_images or urlparse(full).netloc != host:
            continue
        checked_images.add(full)
        _, _, _, headers = request(full, "HEAD")
        length = headers.get("Content-Length") if hasattr(headers, "get") else None
        if length and int(length) > HEAVY_IMAGE_KB * 1024:
            issues.append(f"Heavy image ({int(length) // 1024} KB): {src}")

    for href in set(page.links):
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        full = urldefrag(urljoin(final_url, href))[0]
        if urlparse(full).netloc != host or full in checked_links:
            continue
        checked_links.add(full)
        code, _, _, _ = request(full, "HEAD")
        if code == 0 or code >= 400:
            issues.append(f"Broken internal link ({code}): {href}")

    for issue in issues:
        print("  FIX ", issue)
    if not issues:
        print("  OK   No problems found on this page")
    return len(issues)


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else "https://nripmc.com").rstrip("/") + "/"
    print(f"Checking {base}")
    total = 0
    checked_links, checked_images = set(), set()
    for path in PAGES:
        total += audit_page(base, path, checked_links, checked_images)

    print("\n=== robots.txt and sitemap.xml")
    for path in ("/robots.txt", "/sitemap.xml"):
        status = request(urljoin(base, path))[0]
        print(f"  {path}: {'OK' if status == 200 else 'FIX'} (status {status})")
        total += 0 if status == 200 else 1

    print(f"\nFinished: {total} thing(s) to fix.")


if __name__ == "__main__":
    main()