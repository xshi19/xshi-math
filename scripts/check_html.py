"""Check every assembled page, independent navigation, and old flat redirect.

Run after ``npm run build``. Browser interaction is reviewed separately.
"""

from html.parser import HTMLParser
import json
import re
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

from site_layout import (
    BASE, HTML, LEGACY_BASE, LEGACY_HTML, ORIGIN, REPO, SITES,
    page_file, redirects,
)
from write_legacy_incerto import load_legacy_routes, report_skipped

# The IG home contains a display equation. Only these indexes lack equations.
NO_MATH = {
    "/math/", "/math/incerto/", "/math/normix-theory/", "/math/notation/",
    "/math/incerto/incerto-theorem-concepts/",
    "/math/incerto/incerto-method-concepts/",
    "/math/incerto/incerto-distribution-concepts/",
    "/math/incerto/incerto-empirical-example-concepts/",
    "/math/incerto/incerto-dependency-dag/",
    "/math/incerto/incerto-glossary/",
    "/math/incerto/incerto-external-reading/",
    "/math/incerto/incerto-reading-embrechts/",
    "/math/incerto/incerto-scoft-intro/",
    "/math/incerto/incerto-api-reference/",
    "/math/incerto/incerto-chinese-entry/",
}
HOST = urlsplit(ORIGIN).netloc


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.assets = []
        self.frames = []
        self.explainer_fallbacks = []
        self.explainer_count = 0
        self.home_links = []
        self.ids = set()
        self.math_count = 0
        self.display_math_count = 0
        self.math_errors = 0
        self.canonical = []
        self.refresh = []
        self.robots = []
        self.visible_links = []
        self.redirect_data = []
        self._anchor = None
        self._redirect_data = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        self.math_count += "katex" in classes
        self.display_math_count += "katex-display" in classes
        self.math_errors += "katex-error" in classes
        self.explainer_count += "explainer-frame" in classes
        if tag == "iframe":
            self.frames.append(attrs)
        if tag == "img" and "explainer-fallback" in classes:
            self.explainer_fallbacks.append(attrs)
        for name in ("href", "src"):
            value = attrs.get(name)
            if value:
                self.urls.append(value)
                if tag != "a":
                    self.assets.append(value)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        if "myst-home-link" in classes:
            self.home_links.append(attrs.get("href"))
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.refresh.append(attrs.get("content"))
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            self.robots.extend(attrs.get("content", "").lower().replace(",", " ").split())
        if tag == "a":
            self._anchor = [attrs.get("href"), ""]
        if tag == "script" and attrs.get("id") == "legacy-redirect":
            self._redirect_data = ""

    def handle_data(self, data):
        if self._anchor is not None:
            self._anchor[1] += data
        if self._redirect_data is not None:
            self._redirect_data += data

    def handle_endtag(self, tag):
        if tag == "a" and self._anchor is not None:
            if self._anchor[1].strip():
                self.visible_links.append(self._anchor[0])
            self._anchor = None
        if tag == "script" and self._redirect_data is not None:
            self.redirect_data.append(self._redirect_data)
            self._redirect_data = None


def check_legacy(failures, document):
    pages, mapped, skipped = load_legacy_routes()
    report_skipped(skipped)
    expected_files = {page_file(LEGACY_HTML, old, LEGACY_BASE) for old in pages}
    actual_files = set(LEGACY_HTML.rglob("*.html"))
    for extra in actual_files - expected_files:
        failures.append(f"unexpected legacy compatibility file: {extra}")
    targets = set()
    for page in pages.values():
        path = page_file(LEGACY_HTML, page.old, LEGACY_BASE)
        if not path.is_file():
            failures.append(f"missing legacy compatibility page: {page.old}")
        else:
            source, parser = document(path)
            if parser.canonical != [page.target] or parser.refresh != [f"0; url={page.target}"]:
                failures.append(f"{page.old}: incorrect legacy refresh/canonical")
            if "noindex" not in parser.robots:
                failures.append(f"{page.old}: missing legacy noindex")
            if parser.visible_links != [page.target, *page.fragments.values()]:
                failures.append(f"{page.old}: incorrect visible legacy destinations")
            try:
                data = [json.loads(value) for value in parser.redirect_data]
            except ValueError:
                data = []
            if data != [{"target": page.target, "fragments": page.fragments}]:
                failures.append(f"{page.old}: incorrect legacy JavaScript mapping")
            if not all(code in source for code in (
                "window.location.replace(target.href);",
                "target.search = window.location.search;",
                "target.hash = window.location.hash;",
            )):
                failures.append(f"{page.old}: missing legacy query/hash redirect script")
        for url in page.targets.values():
            parsed = urlsplit(url)
            target = page_file(HTML, parsed.path, BASE)
            targets.add(target)
            if not target.is_file():
                failures.append(f"{page.old}: missing legacy destination: {url}")
                continue
            _, target_parser = document(target)
            if target_parser.refresh:
                failures.append(f"{page.old}: legacy destination is another redirect: {url}")
            if parsed.fragment and unquote(parsed.fragment) not in target_parser.ids:
                failures.append(f"{page.old}: missing legacy destination fragment: {url}")
    print(f"Checked {len(pages)} legacy compatibility pages for {mapped} mapped rows, "
          f"{len(targets)} distinct target pages; {len(skipped)} unresolved rows skipped.")


def toc_files(entries):
    for entry in entries:
        if "file" in entry:
            yield entry["file"]
        yield from toc_files(entry.get("children", []))


def check_explainer(site, failures, document, check_links):
    """Check the actual MyST embed and the standalone page, including CSS fonts."""
    base = f"{site.base}/assets/explainers/"
    directory = HTML / site.key / "assets/explainers"
    note = HTML / site.key / "incerto-pareto/index.html"
    if note.is_file():
        _, page = document(note)
        if not page.explainer_count or not any(
            frame.get("src") == base + "pareto.html" and frame.get("title")
            for frame in page.frames
        ):
            failures.append("Pareto note: missing titled explainer iframe or wrapper")
        if not any(
            image.get("alt") and image.get("src", "").startswith(f"{site.base}/build/")
            and image.get("data-canonical-url") == "../assets/explainers/pareto.svg"
            for image in page.explainer_fallbacks
        ):
            failures.append("Pareto note: missing explainer fallback or alt text")

    frame = directory / "pareto.html"
    if not frame.is_file():
        failures.append(f"missing explainer: {frame}")
        return
    source, parser = document(frame)
    check_links(base + frame.name, parser, site)
    katex = "katex-0.16.22"
    expected = {"../styles/math.css", "explainer.css", "explainer.js", "pareto.js",
                "pareto.svg", f"{katex}/katex.min.css", f"{katex}/katex.min.js"}
    if set(parser.assets) != expected:
        failures.append(f"{frame}: expected only local explainer assets, got {parser.assets}")
    if not 0 <= source.find("</figure>") < source.find('type="range"'):
        failures.append(f"{frame}: expected slider below the figure")
    fonts = {"fonts/KaTeX_Main-Regular.woff2", "fonts/KaTeX_Math-Italic.woff2"}
    required = {f"{katex}/{name}" for name in fonts | {"LICENSE", "fonts/OFL.txt"}}
    for name in expected | required:
        asset = directory / name
        if not asset.is_file() or not asset.stat().st_size:
            failures.append(f"missing explainer asset: {name}")
            continue
        if name == "../styles/math.css":
            if asset.read_bytes() != (REPO / "assets/styles/math.css").read_bytes():
                failures.append("Explainer stylesheet differs from the site stylesheet")
        elif name.endswith(".css"):
            css = asset.read_text()
            urls = set(re.findall(r"""url\(['"]?([^'")]+)""", css))
            if "@import" in css or urls != (fonts if name.startswith(katex) else set()):
                failures.append(f"{name}: expected only the bundled fonts")


def main():
    failures = []
    documents = {}
    old_routes = redirects()
    page_count = 0
    math_count = 0
    shared_css = (REPO / "assets/styles/math.css").read_text().strip()

    def document(path):
        if path not in documents:
            source = path.read_text(encoding="utf-8")
            parser = Links()
            parser.feed(source)
            documents[path] = (source, parser)
        return documents[path]

    def target_for(path):
        target = HTML / path.removeprefix(f"{BASE}/")
        return target if target.is_file() else target / "index.html"

    def check_links(url, parser, site=None):
        styles = set()
        for link in parser.urls:
            parsed = urlsplit(urljoin(f"https://{HOST}{url}", link))
            if parsed.scheme not in {"http", "https"} or parsed.netloc != HOST:
                continue
            path = unquote(parsed.path)
            # Package docs are a separate artifact; never require or copy them.
            if path.startswith("/normix/") and urlsplit(link).netloc:
                continue
            if path == BASE:
                path += "/"
            if not path.startswith(f"{BASE}/"):
                failures.append(f"{url}: URL outside {BASE}/: {link}")
                continue
            if site and link in parser.assets and not path.startswith(f"{site.base}/"):
                failures.append(f"{url}: asset outside its subsite: {link}")
            if site and path.rstrip("/") + "/" in old_routes:
                failures.append(f"{url}: link still uses an old flat route: {link}")
            target = target_for(path)
            if not target.is_file():
                failures.append(f"{url}: missing local target: {link}")
                continue
            if parsed.fragment and target.suffix == ".html":
                _, target_parser = document(target)
                if unquote(parsed.fragment) not in target_parser.ids:
                    failures.append(f"{url}: missing local fragment: {link}")
            if target.suffix == ".css":
                styles.add(target)
        return styles

    for site in SITES:
        directory = HTML / site.key
        sitemap = directory / "sitemap.xml"
        if not sitemap.is_file():
            failures.append(f"{site.base}/: missing sitemap")
        else:
            locations = {node.text for node in ET.parse(sitemap).iter(
                "{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
            )}
            expected_urls = {
                ORIGIN + included.url(page)
                for included in (SITES if not site.key else (site,))
                for page in included.pages
            }
            if locations != expected_urls:
                failures.append(f"{site.base}/: incorrect public sitemap URLs")
        robots = directory / "robots.txt"
        if (not robots.is_file()
                or f"Sitemap: {ORIGIN}{site.base}/sitemap.xml" not in robots.read_text()):
            failures.append(f"{site.base}/: incorrect sitemap discovery URL")
        search = directory / "myst.search.json"
        if not search.is_file():
            failures.append(f"{site.base}/: missing search data")
        else:
            search_paths = {
                urlsplit(record["url"]).path.rstrip("/")
                for record in json.loads(search.read_text()).get("records", [])
            }
            expected_paths = {"", *(f"/{page.stem}" for page in site.pages if page != site.index)}
            if search_paths != expected_paths:
                failures.append(f"{site.base}/: search data does not match this track")
        config_path = directory / "config.json"
        if not config_path.is_file():
            failures.append(f"missing subsite config: {config_path}")
        else:
            config = json.loads(config_path.read_text())
            projects = config.get("projects", [])
            if (config.get("title") != site.title
                    or config.get("options", {}).get("logo_text") != site.title
                    or len(projects) != 1 or projects[0].get("title") != site.title):
                failures.append(f"{site.base}/: incorrect independent branding/project")
            else:
                expected = {str(page.relative_to(REPO)) for page in site.pages}
                if set(toc_files(projects[0].get("toc", []))) != expected:
                    failures.append(f"{site.base}/: TOC does not match this track's sources")
                if projects[0].get("index") != "index":
                    failures.append(f"{site.base}/: hub is not the project index")
                slugs = {page["slug"] for page in projects[0].get("pages", []) if "slug" in page}
                if slugs != {page.stem for page in site.pages if page != site.index}:
                    failures.append(f"{site.base}/: exported pages differ from this track")
            if not site.key:
                for option in ("hide_toc", "hide_outline", "hide_footer_links", "hide_search"):
                    if config.get("options", {}).get(option) is not True:
                        failures.append(f"landing: {option} must be enabled")

        for page in site.pages:
            page_count += 1
            url = site.url(page)
            target = target_for(url)
            if not target.is_file():
                failures.append(f"missing page: {url}")
                continue
            source, parser = document(target)
            if parser.refresh:
                failures.append(f"{url}: content was overwritten by a redirect")
            if url not in NO_MATH:
                math_count += 1
                if not parser.math_count or not parser.display_math_count:
                    failures.append(f"missing rendered display math: {url}")
            if parser.math_errors:
                failures.append(f"KaTeX rendering error: {url}")
            if parser.home_links != [f"{site.base}/"]:
                failures.append(f"{url}: logo does not link to its subsite home")
            styles = check_links(url, parser, site)
            if not any(shared_css in style.read_text() for style in styles):
                failures.append(f"{url}: shared math.css not found in linked styles")
            if "incerto-wiki/blob/" in source or "Technical-Incerto-Python" in source:
                failures.append(f"{url}: stale private source link")
            if not site.key and url == "/math/":
                for track in SITES[1:]:
                    if not any(urlsplit(link).path == f"{track.base}/" for link in parser.urls):
                        failures.append(f"landing: missing link to {track.title}")
                if not any(
                    urlsplit(link).path.rstrip("/") == "/math/notation" for link in parser.urls
                ):
                    failures.append("landing: missing link to shared notation")
            elif (directory / site.old_hub / "index.html").exists():
                failures.append(f"{site.base}/: duplicate nested hub route")

    for old, new in old_routes.items():
        target = target_for(old)
        if not target.is_file():
            failures.append(f"missing redirect: {old}")
            continue
        source, parser = document(target)
        if parser.canonical != [f"https://{HOST}{new}"] or parser.refresh != [f"0; url={new}"]:
            failures.append(f"{old}: incorrect redirect or canonical destination")
        if new not in parser.urls:
            failures.append(f"{old}: missing visible destination link")
        if "window.location.search + window.location.hash" not in source:
            failures.append(f"{old}: redirect does not preserve queries/fragments")
        check_links(old, parser)

    # Auxiliary pages have their own UI outside the book TOC/search.
    incerto = next(site for site in SITES if site.key == "incerto")
    check_explainer(incerto, failures, document, check_links)
    for name in ("concept-graph.html", "concept-list.html"):
        url = f"{incerto.base}/assets/graphs/{name}"
        target = target_for(url)
        if not target.is_file():
            failures.append(f"missing graph asset: {url}")
        else:
            _, parser = document(target)
            check_links(url, parser, incerto)
    graph_path = HTML / "incerto/assets/data/concept-graph.json"
    if not graph_path.is_file():
        failures.append("missing concept-graph.json")
    else:
        graph = json.loads(graph_path.read_text())
        parser = Links()
        for node in graph["nodes"]:
            if not node["url"].startswith(incerto.base + "/incerto-"):
                failures.append(f"graph node outside Incerto notes: {node['url']}")
            parser.urls.append(node["url"])
        check_links(incerto.base + "/assets/data/concept-graph.json", parser, incerto)

    check_legacy(failures, document)

    if failures:
        raise SystemExit("\n".join(sorted(set(failures))))
    print(
        f"Checked {page_count} pages across four sites, {len(old_routes)} redirects, "
        f"{math_count} pages with display math, independent branding/TOCs, "
        "nested /math prefixes, local links/assets/fragments, sitemaps, shared math.css, "
        "and the Pareto explainer."
    )


if __name__ == "__main__":
    main()
