#!/usr/bin/env python3
"""Publish LingStationX downloads to the studio.linglin.art data root (the /download page, models/downloads.ling on the site).

    python tools/publish_downloads.py --site W:/studio.linglin.art --release dist/weekly-YYYYMMDD [--lingos dist] [--keep]

1. copies the program builds of a weekly release (setup.exe, win64.zip, .dmg, .deb, linux tar.gz) and the LingOS images
   (dist/lingos-x86_64/*.iso, dist/lingos-pi5/*-boot.img + kernel8.img + config.txt zipped as one) into <site>/downloads/
2. the complete bundles (tools/make_bundles.py --out <site>/downloads) are expected there already
3. writes <site>/downloads/catalog.tsv (platform, label, file, note: what the page lists, in order) and SHA256SUMS
4. without --keep, removes files of older builds from <site>/downloads/ (anything not in the new catalog, except catalog/sums)

Only files named in catalog.tsv can be downloaded; the folder itself is never served (the site links per user, see the model).
"""
import argparse
import hashlib
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (regex on the file name, platform, label, note), in display order
RULES = [
    (r"-windows-x64-complete\.zip$", "Windows", "Windows - Complete",
     "Windows 10 / 11 x64: the program, instruments, presets, templates, plugins, samples, every AI model and RVC WebUI. Unzip and run LingStationX.exe."),
    (r"-windows-x64-setup\.exe$", "Windows", "Windows installer", "The program alone (no AI models): per-user install, no admin rights."),
    (r"-win64\.zip$", "Windows", "Windows portable", "The program alone, as a folder (no AI models)."),
    (r"-macos-complete\.zip$", "macOS", "macOS - Complete",
     "Apple Silicon and Intel: both apps, every AI model and the sample pack. Run 'Install AI models.command' after dragging the app to Applications."),
    (r"-macos-arm64\.dmg$", "macOS", "macOS Apple Silicon (.dmg)", "The program alone (no AI models)."),
    (r"-macos-x86_64\.dmg$", "macOS", "macOS Intel (.dmg)", "The program alone (no AI models)."),
    (r"-linux-x86_64-complete\.tar\.gz$", "Linux", "Linux x86-64 - Complete", "The program, every AI model and the sample pack. Unpack and run ./LingStationX (or ./install.sh)."),
    (r"-linux-aarch64-complete\.tar\.gz$", "Linux", "Linux ARM64 - Complete", "The same for 64-bit ARM Linux (Raspberry Pi OS 64-bit, ARM laptops)."),
    (r"_amd64\.deb$", "Linux", "Linux x86-64 (.deb)", "The program alone: Debian, Ubuntu, Mint."),
    (r"_arm64\.deb$", "Linux", "Linux ARM64 (.deb)", "The program alone."),
    (r"-linux-x86_64\.tar\.gz$", "Linux", "Linux x86-64 portable", "The program alone, as a folder."),
    (r"-lingos-x86_64\.iso$", "LingOS x86-64", "LingOS x86-64 live ISO",
     "Boots a PC (or a VM) into the LingOS desktop with LingStationX built in. Write it to a USB stick (Rufus, Etcher, dd)."),
    (r"-lingos-pi5\.zip$", "LingOS Raspberry Pi 5", "LingOS for Raspberry Pi 5",
     "The boot image (write it to a microSD card) plus kernel8.img and config.txt to copy onto an existing FAT32 boot partition. See README.txt inside."),
    (r"^SHA256SUMS$", "Checksums", "SHA-256 checksums", "Of every file on this page."),
]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22):
            h.update(b)
    return h.hexdigest()


def copy_new(src, dst_dir):
    dst = dst_dir / src.name
    if dst.exists() and dst.stat().st_size == src.stat().st_size:
        print(f"    have {src.name}")
        return dst
    print(f"    copy {src.name}")
    shutil.copy2(src, dst.with_name(dst.name + ".part"))
    os.replace(dst.with_name(dst.name + ".part"), dst)
    return dst


def newest(folder, pattern):
    c = sorted(folder.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return c[0] if c else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--release", required=True, type=Path)
    ap.add_argument("--lingos", type=Path, default=ROOT / "dist")
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    out = a.site / "downloads"
    out.mkdir(parents=True, exist_ok=True)

    print("==> program builds")
    for pat in ("*-windows-x64-setup.exe", "*-win64.zip", "*-macos-arm64.dmg", "*-macos-x86_64.dmg", "*_amd64.deb", "*_arm64.deb",
                "*-linux-x86_64.tar.gz"):
        p = newest(a.release, pat)
        if p:
            copy_new(p, out)
        else:
            print(f"    (none: {pat})")

    print("==> LingOS")
    iso = newest(a.lingos / "lingos-x86_64", "*.iso")
    if iso:
        copy_new(iso, out)
    pi = a.lingos / "lingos-pi5"
    img = newest(pi, "*-lingos-pi5-boot.img")
    if img:
        z = out / img.name.replace("-boot.img", ".zip")
        if not z.exists():
            print(f"    pack {z.name}")
            with zipfile.ZipFile(z.with_name(z.name + ".part"), "w", zipfile.ZIP_DEFLATED, allowZip64=True) as zf:
                for f in (img, pi / "kernel8.img", pi / "config.txt", pi / "README.txt"):
                    if f.exists():
                        zf.write(f, f.name)
            os.replace(z.with_name(z.name + ".part"), z)
        else:
            print(f"    have {z.name}")

    # keep only the newest build of each kind
    files = sorted((p for p in out.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    rows, seen, keep = [], set(), set()
    for rx, plat, label, note in RULES:
        if rx == r"^SHA256SUMS$":
            continue
        for p in files:
            if re.search(rx, p.name) and rx not in seen and not p.name.endswith(".part"):
                seen.add(rx)
                keep.add(p.name)
                rows.append((plat, label, p.name, note))
    print("==> SHA256SUMS")
    with open(out / "SHA256SUMS", "w", encoding="utf-8", newline="\n") as f:
        for _, _, name, _ in rows:
            f.write(f"{sha256(out / name)}  {name}\n")
    rows.append(("Checksums", "SHA-256 checksums", "SHA256SUMS", "Of every file on this page."))
    with open(out / "catalog.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("# platform\tlabel\tfile\tnote  (written by LingStationX tools/publish_downloads.py)\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    if not a.keep:
        for p in files:
            if p.name not in keep and p.name not in ("catalog.tsv", "SHA256SUMS") and not p.name.endswith(".part"):
                print(f"    remove old {p.name}")
                p.unlink()
    print("==> catalog")
    for r in rows:
        print(f"    {r[0]:24} {r[2]}  {(out / r[2]).stat().st_size / 1e9:.2f} GB")


if __name__ == "__main__":
    main()
