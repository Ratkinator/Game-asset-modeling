#!/usr/bin/env python3
"""Download attributed Blender reference assets from their original sources.

Run from the Game-asset-modeling repository root:
    python3 scripts/fetch_reference_assets.py
    python3 scripts/fetch_reference_assets.py --include-blenderassets

Uses only Python's standard library. Existing files are left untouched unless
--force is supplied. Lowpoly Vault files are checked against published SHA-256.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import pathlib
import shutil
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEST = ROOT / ".claude" / "skills" / "game-asset-modeling" / "assets" / "reference_models"
USER_AGENT = "Game-asset-modeling-reference-library/1.0"

LOWPOLY_FILES = [
    ("natural-arch/source.blend",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/natural-arch/phase4-t01-polish-20261126/source.blend",
     "12b681e4c056f3dce44a49a9e09748a5821e2d049d7daeb8d288b900ac372d5c"),
    ("natural-arch/preview.png",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/natural-arch/phase4-t01-polish-20261126/preview.png",
     "25cb78343a2dc50873cab5e509c1d484e75e1ddc44538ed2128831d0653417a4"),
    ("conifer-tree/source.blend",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/conifer-tree/idle-r001/source.blend",
     "fd300fb8f2da0ee329fe827a06a7654b975f65b0d9fc347c9fa7972a0620717c"),
    ("conifer-tree/preview.webp",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/conifer-tree/idle-r001/preview.webp",
     "1dc5a27e05b9ff194b6637648123c2f95f4e4d16be7679d31a58d31258be8742"),
    ("bothriolepis/source.blend",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/bothriolepis/idle-r001/source.blend",
     "e72c2db7d1f89ffc8356dc49c4cb429b971d9b4b0d67e759920b43fb3939d465"),
    ("bothriolepis/preview.webp",
     "https://raw.githubusercontent.com/s010s/lowpoly-vault/main/assets/additions/bothriolepis/idle-r001/preview.webp",
     "7493176174970f838b093aaf63c646167d2460cd9247d96bc62c1b6aac92890f"),
]

def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()

def write_verified(relative: str, url: str, expected_sha: str, force: bool) -> None:
    target = DEST / "lowpoly-vault" / relative
    if target.exists() and not force:
        print("SKIP existing:", target.relative_to(ROOT))
        return
    data = fetch(url)
    actual = hashlib.sha256(data).hexdigest()
    if actual.lower() != expected_sha.lower():
        raise RuntimeError(
            "SHA-256 mismatch for " + relative + ": expected " + expected_sha +
            ", got " + actual + ". Check the upstream manifest before updating this script."
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    print("OK", target.relative_to(ROOT), "(" + str(len(data)) + " bytes; SHA-256 verified)")

def safe_extract_zip(data: bytes, destination: pathlib.Path, strip_prefix: str = "") -> None:
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            name = member.filename.replace("\\", "/")
            parts = pathlib.PurePosixPath(name).parts
            if name.startswith("/") or ".." in parts:
                continue
            if strip_prefix:
                if not name.startswith(strip_prefix):
                    continue
                name = name[len(strip_prefix):]
            if not name:
                continue
            out = destination / name
            if member.is_dir():
                out.mkdir(parents=True, exist_ok=True)
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as src, out.open("wb") as dst:
                shutil.copyfileobj(src, dst)

def download_repo_archive(repo: str, destination: pathlib.Path, force: bool) -> None:
    marker = destination / ".downloaded-from"
    if marker.exists() and not force:
        print("SKIP existing library:", destination.relative_to(ROOT))
        return
    url = "https://codeload.github.com/" + repo + "/zip/refs/heads/master"
    print("Downloading", repo, "...")
    archive = fetch(url)
    prefix = repo.split("/")[-1] + "-master/"
    if force and destination.exists():
        shutil.rmtree(destination)
    safe_extract_zip(archive, destination, strip_prefix=prefix)
    marker.write_text("https://github.com/" + repo + "\\n", encoding="utf-8")
    print("OK library extracted to", destination.relative_to(ROOT))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-blenderassets", action="store_true",
                        help="also download the larger Dragons-Labs Blender Asset Browser library")
    parser.add_argument("--force", action="store_true",
                        help="replace existing downloaded files/libraries")
    args = parser.parse_args()

    DEST.mkdir(parents=True, exist_ok=True)
    download_repo_archive("pesaksintondji/primitive-assets-library",
                          DEST / "primitive-assets-library", args.force)

    for relative, url, sha in LOWPOLY_FILES:
        write_verified(relative, url, sha, args.force)

    if args.include_blenderassets:
        download_repo_archive("dragons-labs/BlenderAssets",
                              DEST / "dragons-labs-BlenderAssets", args.force)

    print("\\nReference library ready.")
    print("Read references/ASSET-LIBRARY.md for licenses and usage guidance.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
