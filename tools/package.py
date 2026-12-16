"""Build the portable starter from reviewed Git index entries, never local work files."""
import io
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "T3-Portable-Setup.zip"


def staged(path: str) -> bytes:
    return subprocess.check_output(["git", "show", ":" + path], cwd=ROOT)


def collect() -> dict[str, bytes]:
    names = staged("tools/portable-files.txt").decode().splitlines()
    files = {}
    for name in names:
        if (not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)*", name)
                or any(part.startswith(".") for part in name.split("/")[:-1])
                or not (name.endswith(".md") or name == "Workspace/.gitignore")
                or name in files or "/state/" in name or "/private/" in name):
            raise ValueError(f"Invalid portable entry: {name}")
        files[name] = staged(name)
    for name, data in files.items():
        text = data.decode("utf-8")
        if name.startswith("Workspace/00-Manager/templates/") and not name.endswith("/assignment.md"):
            if len([line for line in text.splitlines() if line.strip()]) != 3:
                raise ValueError(f"Expected a blank record template: {name}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            url = urlsplit(target)
            if url.scheme in ("http", "https") or target.startswith("#"):
                continue
            linked = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
            if url.scheme or url.netloc or linked not in files:
                raise ValueError(f"Unresolved local link in {name}: {target}")
    return files


def main() -> None:
    files = collect()
    buf = io.BytesIO()
    with ZipFile(buf, "w") as archive:
        for name, data in files.items():
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(buf) as archive:
        if archive.testzip() or any(archive.read(k) != v for k, v in files.items()):
            raise ValueError("Archive verification failed")
    OUTPUT.write_bytes(buf.getvalue())
    print(f"Verified {len(files)} files in {OUTPUT.name}")


if __name__ == "__main__":
    main()
