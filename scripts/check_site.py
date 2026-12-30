"""Check generated navigation, translations, metadata, and source correspondence."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_site import DOCUMENTS, PAGES, OUTPUT, ROOT, REPOSITORY_URL, read_document, read_metadata, render_markdown


class PageInspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.language = None
        self.title_count = 0
        self.language_switches = 0
        self.navigation = {}
        self.active_navigation = None
        self.current_pages = []
        self.disclosure_count = 0

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        if tag == "nav":
            self.active_navigation = next(
                (name for name in values.get("class", "").split()
                 if name in {"document-tabs", "menu-panel"}), None
            )
            self.navigation[self.active_navigation] = []
        if tag == "details" and values.get("class") == "site-menu":
            self.disclosure_count += 1
        if tag == "a" and self.active_navigation:
            self.navigation[self.active_navigation].append(values.get("href"))
            if values.get("aria-current") == "page":
                self.current_pages.append(values.get("href"))
        if tag == "html":
            self.language = values.get("lang")
        if tag == "h1":
            self.title_count += 1
        if values.get("id"):
            identifier = values["id"]
            assert identifier not in self.ids, f"Duplicate ID: {identifier}"
            self.ids.add(identifier)
        if "language-switch" in values.get("class", "").split():
            self.language_switches += 1
        for name in ("href", "src"):
            if name in values:
                self.links.append(values[name])

    def handle_endtag(self, tag):
        if tag == "nav":
            self.active_navigation = None


def check():
    metadata = read_metadata()
    pages = sorted(OUTPUT.rglob("*.html"))
    assert len(pages) == len(PAGES) * 2, "Expected both languages for each page"
    inspectors = {}
    for path in pages:
        content = path.read_text(encoding="utf-8")
        inspector = PageInspector()
        inspector.feed(content)
        inspectors[path.resolve()] = inspector
        language = "en" if path.parent.name == "en" else "ja"
        assert inspector.language == language, path
        assert inspector.title_count == 1, path
        assert inspector.language_switches == 1, path
        assert inspector.disclosure_count == 1, path
        assert inspector.navigation["document-tabs"] == inspector.navigation["menu-panel"], path
        assert len(inspector.navigation["document-tabs"]) == len(PAGES), path
        assert inspector.current_pages == [path.name, path.name], path
        assert metadata["version"] in content and metadata["status"] in content, path
        filename = next(name for name, value in PAGES.items() if value[0] == path.name)
        _, translations = read_document(filename)
        assert render_markdown(translations[language]) in content, "Source mismatch"
        if filename == "GUIDE.md":
            for document, (destination, _, _) in DOCUMENTS.items():
                assert destination in inspector.links, document
                assert any(link.startswith(REPOSITORY_URL + "/blob/") and link.endswith("/" + document)
                           for link in inspector.links), document

    for path, inspector in inspectors.items():
        for link in inspector.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                assert parts.scheme in {"http", "https", "mailto"}, link
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            assert target.is_relative_to(OUTPUT.resolve()), f"Link escapes output: {link}"
            assert target.is_file(), f"Missing target: {path}: {link}"
            if parts.fragment:
                assert target in inspectors, f"Fragment on non-HTML file: {link}"
                assert unquote(parts.fragment) in inspectors[target].ids, link

    source_files = [ROOT / name for name in PAGES]
    source_files += [ROOT / "assets/style.css", *sorted((ROOT / "scripts").glob("*.py"))]
    for path in source_files:
        raw = path.read_bytes()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"Unexpected BOM: {path}"
        assert b"\r" not in raw and raw.endswith(b"\n"), path
        raw.decode("utf-8")
    print(f"PASS: {len(pages)} pages, matching menus, current-page markers, language/internal links, metadata, source correspondence, UTF-8/LF")
    print("External URLs and live Pages publication require separate verification.")


if __name__ == "__main__":
    check()
