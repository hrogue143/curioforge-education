"""Build and validate a portable CurioForge classroom download using Python 3."""

import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "CurioForge-Education-Offline.zip"
INSTRUCTIONS = """CURIOFORGE EDUCATION
Offline review games

1. Extract the entire ZIP file to a folder on your computer.
2. Open index.html in Chrome, Edge, Firefox, or Safari.
3. Choose a program or keep All programs selected. Choose a game to play.

All seven games, including Shady Shortcuts, are included.
Keep the two folders and the homepage files together. Play works offline.
External references such as Adobe help articles require internet access.

Select the CurioForge logo or All games to return to the homepage.
Open Game guide on the homepage for controls and tips. In Settings,
you can open games in new tabs, increase contrast, or reduce motion.
Choose the program and difficulty inside Shady Shortcuts before starting.

Scores and preferences are browser-specific. For the most space in
Layer Logic, use a computer with a mouse and keyboard.
"""


class OfflineLinkRewriter(HTMLParser):
    """Rewrite marked anchors while preserving the rest of the homepage."""

    def __init__(self, page):
        super().__init__(convert_charrefs=False)
        self.line_starts = [0] + [match.end() for match in re.finditer("\n", page)]
        self.edits = []

    def handle_starttag(self, tag, attrs):
        self.rewrite_tag(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self.rewrite_tag(tag, attrs, self_closing=True)

    def rewrite_tag(self, tag, attrs, self_closing=False):
        destinations = [value for name, value in attrs if name == "data-offline-href"]
        if not destinations:
            return
        if tag != "a" or len(destinations) != 1 or not destinations[0]:
            raise ValueError("data-offline-href must be a nonempty attribute on a link.")
        destination = destinations[0]
        parts = urlsplit(destination)
        if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
            raise ValueError(f"Offline link must point to a file in the collection: {destination}")
        if sum(name == "href" for name, _ in attrs) != 1:
            raise ValueError("A link with data-offline-href must have exactly one href.")

        rewritten = []
        for name, value in attrs:
            if name == "data-offline-href":
                continue
            if name == "href":
                value = destination
            rewritten.append(" " + name + ("" if value is None else '="' + escape(value, quote=True) + '"'))
        replacement = "<a" + "".join(rewritten) + ("/>" if self_closing else ">")
        line, column = self.getpos()
        start = self.line_starts[line - 1] + column
        self.edits.append((start, start + len(self.get_starttag_text()), replacement))


def prepare_offline_page(page):
    parser = OfflineLinkRewriter(page)
    parser.feed(page)
    parser.close()
    for start, end, replacement in reversed(parser.edits):
        page = page[:start] + replacement + page[end:]
    return page


def collect_files():
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    page = prepare_offline_page(page)
    # The offline copy should not link to an archive of itself.
    page = re.sub(r'\s*<a class="offline".*?</a>', "", page, flags=re.DOTALL)
    files = {
        "START-HERE.txt": INSTRUCTIONS.encode("utf-8"),
        "index.html": page.encode("utf-8"),
    }
    paths = [ROOT / "style.css", ROOT / "hub.js"]
    for folder in ("assets", "games"):
        paths.extend(sorted((ROOT / folder).rglob("*")))
    for path in paths:
        if path.is_file() and not path.name.startswith("."):
            files[path.relative_to(ROOT).as_posix()] = path.read_bytes()

    for ref in re.findall(r'(?:src|href)="([^"#]+)"', page):
        if ref.startswith(("https://", "http://", "data:")):
            continue
        if urlsplit(ref).path not in files:
            raise ValueError(f"Missing local file in offline collection: {ref}")
    games = [name for name in files if name.startswith("games/") and name.endswith(".html")]
    if len(games) < 7:
        raise ValueError("The classroom collection must include all seven games.")
    for game in games:
        if b"../index.html" not in files[game]:
            raise ValueError(f"Missing homepage link in {game}")
    return files


def build():
    files = collect_files()
    with TemporaryDirectory(dir=ROOT) as work:
        temp = Path(work) / TARGET.name
        with ZipFile(temp, "w") as archive:
            for name, content in files.items():
                # Stable timestamps avoid changing the ZIP on every build.
                entry = ZipInfo(name, date_time=(2026, 12, 10, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, content, compress_type=ZIP_DEFLATED, compresslevel=8)
        with ZipFile(temp) as archive:
            bad_file = archive.testzip()
            if bad_file:
                raise ValueError(f"ZIP integrity check failed for {bad_file}")
        temp.replace(TARGET)
    print(f"Saved {TARGET.name} ({len(files)} files, {TARGET.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build()
