"""Check structural and local-resource invariants in a generated PRISM deck."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Deck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.pages = []
        self.anchors = set()
        self.resources = []
        self.language = ""
        self.style = ""
        self.placeholders = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "html":
            self.language = attrs.get("lang", "")
            self.style = attrs.get("data-prism-style", "")
        if tag == "section" and "slide" in attrs.get("class", "").split():
            self.pages.append((attrs.get("id"), attrs.get("aria-labelledby")))
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.anchors.add(attrs["href"][1:])
        for key in ("src", "href") if tag == "link" else ("src",):
            if key in attrs:
                self.resources.append(attrs[key])
        self.placeholders |= "data-prism-placeholder" in attrs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    root = args.directory.resolve()
    html = (root / "index.html").read_text(encoding="utf-8")
    deck = Deck()
    deck.feed(html)

    if not deck.language or deck.style not in {"S01", "S02", "S06"}:
        parser.error("Missing language or unsupported PRISM style.")
    if not deck.pages or deck.placeholders or "PRISM HEADING " in html:
        parser.error("Missing slides or unfinished authoring placeholders.")
    if any(count != 1 for count in deck.ids.values()):
        parser.error("Duplicate HTML IDs.")
    if not deck.anchors <= deck.ids.keys():
        parser.error("Unresolved local anchor.")
    for page, label in deck.pages:
        if page not in deck.anchors or label not in deck.ids:
            parser.error(f"Missing navigation or heading for {page!r}.")
    if not {"deck", "prev", "next", "position", "theme"} <= deck.ids.keys():
        parser.error("Missing required navigation elements.")
    for resource in deck.resources:
        if resource.startswith("data:"):
            continue
        url = urlsplit(resource)
        path = (root / unquote(url.path)).resolve()
        if url.scheme or url.netloc or not path.is_relative_to(root) or not path.is_file():
            parser.error(f"Resource must be available inside the local deck: {resource}")
    print(f"{deck.style} · {deck.language} · {len(deck.pages)} slides · static checks passed")


if __name__ == "__main__":
    main()
