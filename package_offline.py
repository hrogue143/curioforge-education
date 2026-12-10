"""Build and validate a portable CurioForge classroom download using Python 3."""

import re
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "CurioForge-Education-Offline.zip"
INSTRUCTIONS = """CURIOFORGE EDUCATION
Offline review games

1. Extract the entire ZIP file to a folder on your computer.
2. Open index.html in Chrome, Edge, Firefox, or Safari.
3. Choose a program or keep All programs selected. Choose a game to play.

Keep the two folders and the homepage files together. Play works offline.
External references such as Adobe help articles require internet access.

Select the CurioForge logo or All games to return to the homepage.
Open Game guide on the homepage for controls and tips. In Settings,
you can open games in new tabs, increase contrast, or reduce motion.

Scores and preferences are browser-specific. For the most space in
Layer Logic, use a computer with a mouse and keyboard.
"""


def collect_files():
    page = (ROOT / "index.html").read_text(encoding="utf-8")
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
        if ref.split("?")[0] not in files:
            raise ValueError(f"Missing local file in offline collection: {ref}")
    games = [name for name in files if name.startswith("games/") and name.endswith(".html")]
    if len(games) < 6:
        raise ValueError("The classroom collection is missing a game.")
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
