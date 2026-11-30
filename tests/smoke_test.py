"""Static smoke test for Harshavardhan- portfolio (stdlib-only)."""

from html.parser import HTMLParser
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class PortfolioHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.ids: list[str] = []
        self.anchors: list[str] = []
        self.local_refs: list[str] = []
        self.imgs: list[dict[str, str]] = []
        self.external_links: list[dict[str, str]] = []
        self.inline_handlers: list[str] = []
        self.buttons: list[dict[str, str]] = []
        self.mismatches: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag not in VOID_TAGS:
            self.stack.append(tag)

        if "id" in attr_map and attr_map["id"]:
            self.ids.append(attr_map["id"])

        for k in attr_map:
            if k.startswith("on"):
                self.inline_handlers.append(f"{tag}.{k}")

        if tag == "a" and "href" in attr_map:
            href = attr_map["href"]
            if href.startswith("#") and len(href) > 1:
                self.anchors.append(href[1:])
            elif href.startswith("http"):
                self.external_links.append(attr_map)
            elif not href.startswith(("mailto:", "tel:", "#")):
                self.local_refs.append(href)

        if tag in ("img", "script") and "src" in attr_map:
            src = attr_map["src"]
            if not src.startswith(("http://", "https://", "data:")):
                self.local_refs.append(src)

        if tag == "link" and "href" in attr_map:
            href = attr_map["href"]
            if not href.startswith(("http://", "https://", "data:")):
                self.local_refs.append(href)

        if tag == "img":
            self.imgs.append(attr_map)

        if tag == "button":
            self.buttons.append(attr_map)

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID_TAGS:
            return
        if not self.stack or self.stack[-1] != tag:
            self.mismatches.append(f"Unexpected </{tag}>; stack={self.stack[-3:]}")
        else:
            self.stack.pop()


def run_checks() -> int:
    failures: list[str] = []

    def check(name: str, condition: bool, detail: str = "") -> None:
        if condition:
            print(f"PASS: {name}")
        else:
            msg = f"FAIL: {name}" + (f" ({detail})" if detail else "")
            print(msg)
            failures.append(msg)

    for fname in ("index.html", "style.css", "script.js", "README.md"):
        check(f"exists: {fname}", os.path.isfile(os.path.join(ROOT, fname)))

    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
        html = f.read()
    with open(os.path.join(ROOT, "style.css"), encoding="utf-8") as f:
        css = f.read()
    with open(os.path.join(ROOT, "script.js"), encoding="utf-8") as f:
        js = f.read()

    parser = PortfolioHTMLParser()
    parser.feed(html)

    check("HTML: no mismatched/unclosed tags", not parser.mismatches and not parser.stack, str(parser.mismatches or parser.stack))
    check("HTML: no duplicate ids", len(parser.ids) == len(set(parser.ids)))
    check("HTML: no inline event handlers", not parser.inline_handlers)
    check("HTML: skip link targets #main", "main" in parser.ids and "main" in parser.anchors)
    check("HTML: all #anchors resolve", all(a in parser.ids for a in parser.anchors))
    check("HTML: all local file references exist", all(os.path.isfile(os.path.join(ROOT, ref)) for ref in parser.local_refs))
    check("HTML: every <img> has non-empty alt", all(img.get("alt", "").strip() for img in parser.imgs))
    check("HTML: all external links use https and noopener", all(link.get("href", "").startswith("https://") and "noopener" in link.get("rel", "") for link in parser.external_links))
    check("HTML: all buttons specify type", all(btn.get("type") in ("button", "submit", "reset") for btn in parser.buttons))

    check("JS: balanced braces and parens", js.count("{") == js.count("}") and js.count("(") == js.count(")"))
    check("JS: checks prefers-reduced-motion", "prefers-reduced-motion" in js)
    check("JS: updates aria-expanded", "aria-expanded" in js)

    check("CSS: balanced braces", css.count("{") == css.count("}"))
    check("CSS: skip-link styles present", ".skip-link" in css)
    check("CSS: focus-visible styles present", ":focus-visible" in css)
    check("CSS: prefers-reduced-motion styles present", "prefers-reduced-motion" in css)

    print(f"\n{16 - len(failures)} passed, {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
