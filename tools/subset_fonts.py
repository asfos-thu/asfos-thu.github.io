"""Refresh the Chinese web fonts from the two Google Fonts variable TTFs."""

from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]


class PageText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.heading = False
        self.serif = set()
        self.sans = set()

    def handle_starttag(self, tag, attrs):
        if tag in ("h1", "h2"):
            self.heading = True

    def handle_endtag(self, tag):
        if tag in ("h1", "h2"):
            self.heading = False

    def handle_data(self, data):
        chars = self.serif if self.heading else self.sans
        # The Latin fonts cover the site's Western punctuation and symbols.
        chars.update(ord(c) for c in data if ord(c) >= 0x3000)


def build(source, style, chars):
    font = TTFont(source, recalcTimestamp=False)
    if font["name"].getDebugName(16) != f"Noto {style} SC":
        raise ValueError(f"Expected the Noto {style} SC variable font")
    missing = chars.difference(font.getBestCmap())
    if missing:
        raise ValueError(f"Missing characters in {source}: {''.join(map(chr, sorted(missing)))}")
    options = subset.Options()
    options.name_IDs += [13, 14, 16, 17]
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=chars)
    subsetter.subset(font)
    font.flavor = "woff2"
    target = ROOT / "assets" / "fonts" / f"noto-{style.lower()}-sc.woff2"
    font.save(target)
    print(f"{target.name}: {len(chars)} characters, {target.stat().st_size} bytes")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("serif_ttf", type=Path)
    parser.add_argument("sans_ttf", type=Path)
    args = parser.parse_args()
    pages = PageText()
    for filename in ("index.html", "zh.html"):
        pages.feed((ROOT / filename).read_text(encoding="utf-8"))
    pages.close()
    build(args.serif_ttf, "Serif", pages.serif)
    build(args.sans_ttf, "Sans", pages.sans)
