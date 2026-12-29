#!/usr/bin/env python3
"""Validate the Red Ultimatrix pet repository (store index, pack, zip, checksum and docs assets).

Standard library only. Run from anywhere:

    python3 tools/validate.py

Exit code 0 when everything passes, 1 when any check fails.
"""
from __future__ import annotations

import hashlib
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PET_DIR = ROOT / "pets" / "redultimatrix"
PACK_DIR = PET_DIR / "pack"
DIST_ZIP = ROOT / "dist" / "redultimatrix.zip"
CHECKSUM_FILE = ROOT / "dist" / "redultimatrix.zip.sha256"

EXPECTED_ALIENS = {
    "toAmpfibian": "Ampfibian",
    "toArmodrillo": "Armodrillo",
    "toChamalien": "Chamalien",
    "toClockwork": "Clockwork",
    "toEatle": "Eatle",
    "toFasttrack": "Fasttrack",
    "toJuryrigg": "Juryrigg",
    "toNRG": "NRG",
    "toTerraspin": "Terraspin",
    "toWaterhazard": "Waterhazard",
    "toUltimateBigChill": "Ultimate Big Chill",
    "toUltimateCannonbolt": "Ultimate Cannonbolt",
    "toUltimateEchoEcho": "Ultimate Echo Echo",
    "toUltimateHumungousaur": "Ultimate Humungousaur",
    "toUltimateSpidermonkey": "Ultimate Spidermonkey",
    "toUltimateSwampfire": "Ultimate Swampfire",
    "toUltimateWayBig": "Ultimate Way Big",
    "toUltimateWildmutt": "Ultimate Wildmutt",
}
ALIEN_SLUGS = [
    "ampfibian", "armodrillo", "chamalien", "clockwork", "eatle", "fasttrack",
    "juryrigg", "nrg", "terraspin", "waterhazard",
    "ultimatebigchill", "ultimatecannonbolt", "ultimateechoecho",
    "ultimatehumungousaur", "ultimatespidermonkey", "ultimateswampfire",
    "ultimatewaybig", "ultimatewildmutt",
]
EXPECTED_ANIMATIONS = 44
EXPECTED_FRAMES = 257
EXPECTED_SPECIAL_FRAMES = 23
REQUIRED_STATES = [
    "idle", "thinking", "working", "juggling", "sweeping",
    "notification", "attention", "error", "sleeping", "waking",
]
REQUIRED_REACTIONS = ["tapLeft", "tapRight", "tickle", "annoyed", "drag"]
DOC_ASSETS = [
    "banner.png", "demo.gif", "aliens-grid.png", "social-preview.png", "index.html",
] + [f"aliens/{slug}.png" for slug in ALIEN_SLUGS]

errors: list[str] = []
warnings: list[str] = []


def check(cond: bool, message: str) -> bool:
    if not cond:
        errors.append(message)
    return cond


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_info(data: bytes, label: str) -> tuple[int, int] | None:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{label}: not a PNG file")
        return None
    if data[12:16] != b"IHDR":
        errors.append(f"{label}: PNG missing IHDR chunk")
        return None
    w, h = struct.unpack(">II", data[16:24])
    check(w > 0 and h > 0, f"{label}: invalid PNG dimensions {w}x{h}")
    return w, h


def check_png_file(path: Path, label: str) -> tuple[int, int] | None:
    if not path.is_file():
        errors.append(f"{label}: missing file {path.relative_to(ROOT)}")
        return None
    return png_info(path.read_bytes(), label)


def validate_store_and_index() -> tuple[dict, dict]:
    # --- store.json ---
    store_path = PET_DIR / "store.json"
    store: dict = {}
    if check(store_path.is_file(), "pets/redultimatrix/store.json: missing"):
        try:
            store = json.loads(store_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"store.json: invalid JSON: {exc}")
    if store:
        for key in ["id", "name", "version", "description", "authors", "license"]:
            check(bool(store.get(key)), f"store.json: missing field '{key}'")
        check(store.get("id") == "redultimatrix", "store.json: id must be 'redultimatrix'")
        check(store.get("version") == "1.0.0", "store.json: version must be '1.0.0'")
        check(len(str(store.get("description", ""))) <= 300, "store.json: description longer than 300 chars")
        check(store.get("authors") and isinstance(store["authors"], list), "store.json: authors must be a non-empty list")
        check(store.get("source") == "https://github.com/RDNRDEV/red-ultimatrix-pet",
              "store.json: unexpected source URL")

    # --- index.json ---
    index: dict = {}
    index_path = ROOT / "index.json"
    if check(index_path.is_file(), "index.json: missing"):
        try:
            index = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"index.json: invalid JSON: {exc}")
    if index:
        check(index.get("format") == "antigem-pet-index", "index.json: wrong format")
        check(index.get("format_version") == 1, "index.json: wrong format_version")
        check(index.get("repository") == "RDNRDEV/red-ultimatrix-pet", "index.json: wrong repository")
        pets = index.get("pets") or []
        check(len(pets) == 1, f"index.json: expected 1 pet, found {len(pets)}")
        if pets:
            entry = pets[0]
            check(entry.get("id") == store.get("id"), "index.json: pet id differs from store.json")
            check(entry.get("name") == store.get("name"), "index.json: name differs from store.json")
            check(entry.get("version") == store.get("version"), "index.json: version differs from store.json")
            check(entry.get("license") == store.get("license"), "index.json: license differs from store.json")
            check(entry.get("zip") == "dist/redultimatrix.zip", "index.json: zip must be dist/redultimatrix.zip")
            check(entry.get("preview") == "pets/redultimatrix/preview.png", "index.json: unexpected preview path")
            check(bool(entry.get("sha256")), "index.json: missing sha256")
            check(bool(entry.get("preview_sha256")), "index.json: missing preview_sha256")
            check(entry.get("pixel_art") is False, "index.json: pixel_art must be false")
            check(entry.get("animations") == EXPECTED_ANIMATIONS, "index.json: wrong animation count")
            check(entry.get("frames") == EXPECTED_FRAMES, "index.json: wrong frame count")
            check(set(entry.get("states") or []) == set(REQUIRED_STATES), "index.json: wrong states list")
            check(set(entry.get("reactions") or []) == set(REQUIRED_REACTIONS), "index.json: wrong reactions list")
            check(entry.get("size") == DIST_ZIP.stat().st_size if DIST_ZIP.is_file() else False,
                  "index.json: size does not match dist/redultimatrix.zip")

    # --- preview ---
    preview_path = PET_DIR / "preview.png"
    dims = check_png_file(preview_path, "preview.png")
    if dims:
        check(dims == (256, 256), f"preview.png: expected 256x256, got {dims[0]}x{dims[1]}")
    if preview_path.is_file() and index.get("pets"):
        entry = index["pets"][0]
        check(sha256_file(preview_path) == entry.get("preview_sha256"),
              "index.json: preview_sha256 does not match pets/redultimatrix/preview.png")
        check(entry.get("preview_commit") is None or len(str(entry.get("preview_commit"))) == 40,
              "index.json: preview_commit must be a full 40-char commit or omitted")
        check(entry.get("commit") is None or len(str(entry.get("commit"))) == 40,
              "index.json: commit must be a full 40-char commit or omitted")

    # --- checksum file + zip hash ---
    if check(DIST_ZIP.is_file(), "dist/redultimatrix.zip: missing"):
        zip_sha = sha256_file(DIST_ZIP)
        if index.get("pets"):
            check(zip_sha == index["pets"][0].get("sha256"),
                  "dist/redultimatrix.zip: SHA-256 does not match index.json")
        if check(CHECKSUM_FILE.is_file(), "dist/redultimatrix.zip.sha256: missing"):
            lines = [ln.strip() for ln in CHECKSUM_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
            check(len(lines) == 1, "dist/redultimatrix.zip.sha256: expected exactly one line")
            if lines:
                parts = lines[0].split()
                check(len(parts) >= 2 and parts[0] == zip_sha and parts[1].lstrip("*") == "redultimatrix.zip",
                      "dist/redultimatrix.zip.sha256: checksum or filename mismatch")
    return store, index


def validate_pack(pack: dict, label: str, png_lookup) -> None:
    """Validate a pack.json. png_lookup(name) returns (bytes|None, label)."""
    check(isinstance(pack, dict), f"{label}: pack.json must be an object")
    if not isinstance(pack, dict):
        return
    check(pack.get("schema") == 1, f"{label}: schema must be 1")
    check(pack.get("id") == "redultimatrix", f"{label}: id must be 'redultimatrix'")
    check(pack.get("pixelArt") is False, f"{label}: pixelArt must be false")
    check(pack.get("source") == "https://github.com/RDNRDEV/red-ultimatrix-pet", f"{label}: wrong source URL")
    pack_desc = str(pack.get("description", ""))
    check("10 Ultimate Alien origin aliens" in pack_desc,
          f"{label}: description should mention the 10 Ultimate Alien origin aliens")
    check("46 aliens" not in pack_desc, f"{label}: description still mentions 46 aliens")
    canvas = pack.get("canvas") or {}
    check(canvas.get("w") == 200 and canvas.get("h") == 200, f"{label}: canvas must be 200x200")
    check(pack.get("contentBox") == {"x": 21, "y": 23, "w": 160, "h": 151}, f"{label}: unexpected contentBox")
    check(pack.get("anchor") == {"x": 101, "baseline": 174}, f"{label}: unexpected anchor")
    check(isinstance(pack.get("animations"), dict), f"{label}: animations must be an object")
    anims = pack.get("animations") or {}
    check(len(anims) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} animations, found {len(anims)}")
    total_frames = 0
    used_sheets: set[str] = set()
    for name, anim in anims.items():
        if not isinstance(anim, dict):
            errors.append(f"{label}: animation '{name}' must be an object")
            continue
        sheet = anim.get("sheet")
        check(isinstance(sheet, str) and sheet.endswith(".png"), f"{label}: animation '{name}' has no PNG sheet")
        if not isinstance(sheet, str):
            continue
        used_sheets.add(sheet)
        data, sheet_label = png_lookup(sheet)
        if data is None:
            errors.append(f"{label}: animation '{name}' references missing sheet {sheet}")
            continue
        info = png_info(data, sheet_label)
        fw, fh = anim.get("frameW"), anim.get("frameH")
        cols = anim.get("cols")
        anim_frames = anim.get("frames") or []
        check(isinstance(fw, int) and fw > 0 and isinstance(fh, int) and fh > 0,
              f"{label}: animation '{name}' has invalid frameW/frameH")
        check(isinstance(cols, int) and cols > 0, f"{label}: animation '{name}' has invalid cols")
        check(bool(anim_frames), f"{label}: animation '{name}' has no frames")
        total_frames += len(anim_frames)
        if info and isinstance(fw, int) and isinstance(fh, int) and isinstance(cols, int):
            rows = max(1, len(anim_frames) // cols + (1 if len(anim_frames) % cols else 0))
            max_idx = max((int(f.get("i", 0)) for f in anim_frames if isinstance(f, dict)), default=0)
            needed_rows = max_idx // cols + 1
            check(info[0] == fw * cols, f"{label}: sheet {sheet} width {info[0]} != {fw * cols}")
            check(info[1] >= fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} too small for {needed_rows} rows of {fh}px")
            check(info[1] == fh * rows or info[1] == fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} does not match its grid")
            del rows
        for idx, frame in enumerate(anim_frames):
            if not isinstance(frame, dict):
                errors.append(f"{label}: animation '{name}' frame {idx} must be an object")
                continue
            i = frame.get("i")
            ms = frame.get("ms")
            check(isinstance(i, int) and i >= 0, f"{label}: animation '{name}' frame {idx} bad index")
            check(isinstance(ms, int) and 0 < ms <= 5000, f"{label}: animation '{name}' frame {idx} bad duration")
            if isinstance(i, int) and isinstance(cols, int) and isinstance(info, tuple) and fh:
                check(i < cols * (info[1] // fh), f"{label}: animation '{name}' frame {idx} index out of sheet")

    check(total_frames == EXPECTED_FRAMES,
          f"{label}: expected {EXPECTED_FRAMES} frames, found {total_frames}")

    # states / reactions / form transformations
    states = pack.get("states") or {}
    for state in REQUIRED_STATES:
        check(state in states, f"{label}: missing state '{state}'")
        for anim_name in states.get(state) or []:
            check(anim_name in anims, f"{label}: state '{state}' references missing animation '{anim_name}'")
    reactions = pack.get("reactions") or {}
    for r in REQUIRED_REACTIONS:
        check(r in reactions, f"{label}: missing reaction '{r}'")
    for r in ["tapLeft", "tapRight", "tickle"]:
        picks = reactions.get(r) or []
        check(len(picks) == len(EXPECTED_ALIENS),
              f"{label}: reaction '{r}' must list all {len(EXPECTED_ALIENS)} transformations")
        check(set(picks) == set(EXPECTED_ALIENS), f"{label}: reaction '{r}' transformations differ from expected roster")
        check(len(set(picks)) == len(picks), f"{label}: reaction '{r}' has duplicate transformations")
    for anim_name, alien in EXPECTED_ALIENS.items():
        check(anim_name in anims, f"{label}: missing transformation animation '{anim_name}' ({alien})")
        check((anims.get(anim_name) or {}).get("loop") is False,
              f"{label}: '{anim_name}' should be a one-shot animation")
        check(len((anims.get(anim_name) or {}).get("frames") or []) == 8,
              f"{label}: '{anim_name}' should have 8 steps")
    check("special" in anims, f"{label}: missing 'special' montage animation")
    check(len((anims.get("special") or {}).get("frames") or []) == EXPECTED_SPECIAL_FRAMES,
          f"{label}: special montage should cycle through all {len(EXPECTED_ALIENS)} forms")
    antigem = pack.get("antigem") or {}
    special = antigem.get("special") or {}
    check(special.get("anim") == "special", f"{label}: antigem.special.anim must be 'special'")
    events = antigem.get("events") or {}
    for anim_name in EXPECTED_ALIENS:
        evs = events.get(anim_name) or []
        check(bool(evs), f"{label}: missing event bubble for '{anim_name}'")
        if evs:
            check(evs[0].get("say") == EXPECTED_ALIENS[anim_name] + "!",
                  f"{label}: event say for '{anim_name}' should be '{EXPECTED_ALIENS[anim_name]}!'")
    check(bool(events.get("special")), f"{label}: missing event for 'special'")
    return used_sheets


def validate_zip_and_pack() -> None:
    pack_path = PACK_DIR / "pack.json"
    if not check(pack_path.is_file(), "pets/redultimatrix/pack/pack.json: missing"):
        return
    try:
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"pack.json: invalid JSON: {exc}")
        return

    disk_files = {p.name for p in PACK_DIR.iterdir() if p.is_file()}
    check("pack.json" in disk_files, "pack directory: pack.json missing")

    def disk_lookup(name: str):
        p = PACK_DIR / name
        if not p.is_file():
            return None, f"pets/redultimatrix/pack/{name}"
        return p.read_bytes(), f"pets/redultimatrix/pack/{name}"

    used = validate_pack(pack, "pack.json", disk_lookup)
    if isinstance(used, set):
        missing_sheets = sorted(s for s in used if s not in disk_files)
        if missing_sheets:
            errors.append(f"pack directory: missing sheets {missing_sheets}")
        extra_files = sorted(disk_files - used - {"pack.json"})
        if extra_files:
            warnings.append(f"pack directory: unused files {extra_files}")

    # --- zip ---
    if not DIST_ZIP.is_file():
        return
    try:
        with zipfile.ZipFile(DIST_ZIP) as zf:
            bad = zf.testzip()
            check(bad is None, f"dist/redultimatrix.zip: corrupt entry {bad}")
            names = zf.namelist()
            check(len(names) == len(set(names)), "dist/redultimatrix.zip: duplicate entries")
            for name in names:
                check(not name.startswith("/") and ".." not in Path(name).parts and "\\" not in name,
                      f"dist/redultimatrix.zip: unsafe path {name}")
            check("pack.json" in names, "dist/redultimatrix.zip: pack.json missing")
            check(set(names) == disk_files, "dist/redultimatrix.zip: entries differ from pets/redultimatrix/pack files")
            if "pack.json" in names:
                zip_pack_bytes = zf.read("pack.json")
                check(zip_pack_bytes == pack_path.read_bytes(),
                      "dist/redultimatrix.zip: pack.json differs from pets/redultimatrix/pack/pack.json")
                try:
                    zip_pack = json.loads(zip_pack_bytes.decode("utf-8"))

                    def zip_lookup(name: str):
                        if name not in names:
                            return None, f"dist/redultimatrix.zip!{name}"
                        return zf.read(name), f"dist/redultimatrix.zip!{name}"

                    validate_pack(zip_pack, "dist/redultimatrix.zip", zip_lookup)
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"dist/redultimatrix.zip: invalid pack.json: {exc}")
    except zipfile.BadZipFile as exc:
        errors.append(f"dist/redultimatrix.zip: not a valid zip file: {exc}")


def validate_docs() -> None:
    for rel in ["README.md", "NOTICE.md", "LICENSE-CODE", "CHANGELOG.md"]:
        p = ROOT / rel
        check(p.is_file() and p.stat().st_size > 100, f"{rel}: missing or empty")
    docs = ROOT / "docs"
    for rel in DOC_ASSETS:
        p = docs / rel
        if not check(p.is_file() and p.stat().st_size > 0, f"docs/{rel}: missing or empty"):
            continue
        if rel.endswith(".png"):
            info = png_info(p.read_bytes(), f"docs/{rel}")
            if info and rel.startswith("aliens/"):
                check(info == (360, 400) or info == (360, 360) or info == (320, 360),
                      f"docs/{rel}: unexpected card dimensions {info[0]}x{info[1]}")
    social = docs / "social-preview.png"
    if social.is_file():
        check(social.stat().st_size < 1_000_000, "docs/social-preview.png: must be under 1 MB for GitHub")
    demo = docs / "demo.gif"
    if demo.is_file():
        data = demo.read_bytes()
        check(data[:6] in (b"GIF87a", b"GIF89a"), "docs/demo.gif: not a GIF file")
        check(len(data) < 10_000_000, "docs/demo.gif: larger than 10 MB (README will not render it)")
    html = docs / "index.html"
    if html.is_file():
        text = html.read_text(encoding="utf-8")
        for needle in ["demo.gif", "aliens/waterhazard.png", "aliens/ultimatebigchill.png",
                       "https://github.com/RDNRDEV/red-ultimatrix-pet",
                       "https://rdnrdev.github.io/red-ultimatrix-pet/",
                       "dist/redultimatrix.zip",
                       "releases/download/v1.0.0/redultimatrix.zip",
                       "releases/tag/v1.0.0",
                       "10 Ultimate Alien origin aliens",
                       "18 forms", "44 animations", "257 frames",
                       "dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489"]:
            check(needle in text, f"docs/index.html: expected to reference {needle}")
        check("</html>" in text.lower(), "docs/index.html: missing closing </html>")
        for slug in ALIEN_SLUGS:
            check(f"aliens/{slug}.png" in text, f"docs/index.html: missing gallery card aliens/{slug}.png")
        for removed in ["heatblast", "fourarms", "alienx", "swampfire", "gravattack", "shocksquatch", "bigchill", "xlr8", "diamondhead"]:
            check(f"aliens/{removed}.png" not in text, f"docs/index.html: still references removed card aliens/{removed}.png")
        for old in ["omnitrix-pet", "Omnitrix logo", "wiuaahq",
                    "v1.2.0", "v1.1.0", "releases/tag/1.0.0", "fce150dbd8d99113125242ca2ad4157cb86b7ad4be8046e98a36b36ad4420a4c",
                    "63dcdd8bc5bb6ca9dd43021715e8f6ded52ea1874ac69dcfb51c8d4a6cec70ea", "e1a3a37e7f79f948b4051a91d326e06f5c1f6168c0e755c98e9d7e815d7b00e2"]:
            check(old not in text, f"docs/index.html: still references old string '{old}'")
    readme = ROOT / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        for needle in ["releases/download/v1.0.0/redultimatrix.zip", "releases/tag/v1.0.0",
                       "10 Ultimate Alien origin aliens", "18 forms",
                       "44 animations", "257 frames",
                       "dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489"]:
            check(needle in text, f"README.md: expected to reference {needle}")
        for slug in ALIEN_SLUGS:
            check(f"docs/aliens/{slug}.png" in text, f"README.md: missing link docs/aliens/{slug}.png")
        for removed in ["heatblast", "fourarms", "alienx", "swampfire", "gravattack", "shocksquatch", "bigchill", "xlr8", "diamondhead"]:
            check(f"docs/aliens/{removed}.png" not in text, f"README.md: still links removed card docs/aliens/{removed}.png")
        for old in ["omnitrix-pet", "wiuaahq", "v1.2.0", "v1.1.0", "releases/tag/1.0.0",
                    "fce150dbd8d99113125242ca2ad4157cb86b7ad4be8046e98a36b36ad4420a4c",
                    "e1a3a37e7f79f948b4051a91d326e06f5c1f6168c0e755c98e9d7e815d7b00e2"]:
            check(old not in text, f"README.md: still references old string '{old}'")
    changelog = ROOT / "CHANGELOG.md"
    if changelog.is_file():
        text = changelog.read_text(encoding="utf-8")
        for needle in ["## [1.0.0]", "44 animations / 257 frames",
                       "6,725,841", "dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489",
                       "releases/tag/v1.0.0"]:
            check(needle in text, f"CHANGELOG.md: missing '{needle}'")
    notice = ROOT / "NOTICE.md"
    if notice.is_file():
        text = notice.read_text(encoding="utf-8")
        check("All 10 Ultimate Alien origin alien artworks" in text,
              "NOTICE.md: missing 10 Ultimate Alien origin alien artwork credit line")
        check("All 46 alien artworks" not in text,
              "NOTICE.md: still mentions all 46 alien artworks")
        check("https://ben10.fandom.com/wiki/File:UHUA.png" in text,
              "NOTICE.md: Ultimate Humungousaur must credit the green File:UHUA.png artwork")
        check("Negative_Ultimate_Humungousaur" not in text,
              "NOTICE.md: still credits the Negative Ultimate Humungousaur artwork")
    for rel in ["NOTICE.md", "CHANGELOG.md"]:
        p = ROOT / rel
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            for old in ["omnitrix-pet", "wiuaahq", "Omnitrix —"]:
                check(old not in text, f"{rel}: still references old string '{old}'")
    check(not (ROOT / "LICENSE").exists(),
          "LICENSE: use LICENSE-CODE only (do not put a repo-wide MIT LICENSE over fan artwork)")
    check(len(list((docs / "aliens").glob("*.png"))) == len(ALIEN_SLUGS),
          f"docs/aliens: expected {len(ALIEN_SLUGS)} form cards")


def main() -> int:
    validate_store_and_index()
    validate_zip_and_pack()
    validate_docs()

    print("Red Ultimatrix pet repository validation")
    print("------------------------------------")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print(f"OK: store index, {EXPECTED_ANIMATIONS} animations / {EXPECTED_FRAMES} frames, "
          f"{len(EXPECTED_ALIENS)} forms, zip contents, checksum and docs assets are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
