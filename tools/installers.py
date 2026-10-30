#!/usr/bin/env python3
"""LingStationX installers: Windows setup.exe, macOS .dmg, Linux .deb (+ install.sh in the portable archive).

    python tools/installers.py win        dist/LingStationX-<ver>-win64/            -> dist/installers/LingStationX-<ver>-windows-x64-setup.exe   (Inno Setup 6)
    python tools/installers.py mac        dist/LingStationX-<ver>-macos-<arch>/     -> dist/installers/LingStationX-<ver>-macos-<arch>.dmg         (hdiutil, a Mac)
    python tools/installers.py lin        dist/LingStationX-<ver>-linux-x86_64/     -> dist/installers/lingstationx_<ver>_amd64.deb                (any host)
    python tools/installers.py all        every one of those whose portable folder exists and whose tools this host has

They pack the portable folders `tools/build.py <target>` stages; `python tools/build.py win lin mac --installers` runs both steps.
Options: --dist DIR (default dist), --build-id ID (appended to the version as +ID: the weekly builds pass the date, so every
week's files have their own names; also read from $LSX_BUILD_ID).

What each installer does
  Windows  a per-user install (no admin rights) to %LOCALAPPDATA%\\Programs\\LingStation, Start-menu and optional desktop shortcuts, an uninstaller
           that keeps your projects. The program keeps its settings, projects and caches next to the exe, so the folder is user-writable.
           The Qwen / Whisper models are not bundled (tools/make_installer.ps1 builds the big all-models installer): Settings > AI points at a .gguf.
  macOS    LingStationX.app (icon, ad-hoc signed so Apple Silicon will run it) in a disk image with an Applications shortcut. Unsigned and not notarized: the
           first launch is right-click > Open (or  xattr -dr com.apple.quarantine /Applications/LingStationX.app ). The app keeps its settings and
           projects inside the bundle, so drag it to /Applications as the user who will use it.
  Linux    a .deb (amd64) that puts the program in /usr/lib/lingstationx and a `lingstationx` command + menu entry in place. The program keeps its
           settings and projects next to its executable, which /usr/lib must not be written to, so the command gives every user a working folder
           (~/.local/share/LingStationX: a copy of the executable, links to the read-only files, real projects/ cache/ renders/ assets/models/)
           and refreshes it when the package is upgraded. The portable .tar.gz has install.sh / uninstall.sh for other distributions.
"""
import argparse
import gzip
import io
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = {"Windows": "win", "Linux": "lin", "Darwin": "mac"}.get(platform.system(), platform.system().lower())
NAME = "LingStationX"


def log(msg):
    print(f"==> {msg}", flush=True)


def version():
    m = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "Ling.toml").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "0.0.0"


def find_stage(dist, glob):
    c = sorted((p for p in dist.glob(glob) if p.is_dir()), key=lambda p: p.stat().st_mtime, reverse=True)
    return c[0] if c else None


# ── Windows ──────────────────────────────────────────────────────────────────
def find_iscc():
    for c in (os.environ.get("ISCC"), shutil.which("ISCC"), shutil.which("iscc"),
              r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe", r"C:\Program Files\Inno Setup 6\ISCC.exe"):
        if c and Path(c).exists():
            return c
    return None


def make_ico(dst):
    try:
        from PIL import Image
        Image.open(ROOT / "assets" / "icon.png").convert("RGBA").save(dst, sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        return dst
    except Exception as e:  # no Pillow: the installer gets Inno's default icon
        log(f"no icon.ico ({e})")
        return None


def win_installer(dist, ver, out):
    stage = find_stage(dist, "LingStationX-*-win64")
    if not stage or not (stage / "LingStationX.exe").exists():
        raise SystemExit("no staged Windows folder in %s (python tools/build.py win first)" % dist)
    iscc = find_iscc()
    if not iscc:
        raise SystemExit("Inno Setup 6 not found (choco install innosetup, or set $ISCC)")
    out.mkdir(parents=True, exist_ok=True)
    name = f"{NAME}-{ver}-windows-x64-setup"
    for f in out.glob(name + "*"):
        f.unlink()
    args = [iscc, f"/DStage={stage}", f"/DVersion={ver}", f"/DOut={out}", f"/DOutName={name}", "/DExe=LingStationX.exe",
            "/DAppTitle=LingStationX"]
    ico = make_ico(dist / "icon.ico")
    if ico:
        args.append(f"/DIcon={ico}")
    args.append(str(ROOT / "tools" / "LingStation.iss"))
    log(" ".join(args))
    subprocess.run(args, check=True)
    return out / (name + ".exe")


# ── macOS ────────────────────────────────────────────────────────────────────
def mac_icns(app, ver):
    """AppIcon.icns from assets/icon.png (sips + iconutil are part of macOS) and the Info.plist entry that uses it"""
    res = app / "Contents" / "Resources"
    res.mkdir(parents=True, exist_ok=True)
    iconset = res / "AppIcon.iconset"
    iconset.mkdir(exist_ok=True)
    src = ROOT / "assets" / "icon.png"
    for size in (16, 32, 64, 128, 256, 512):
        for scale, px in ((1, size), (2, size * 2)):
            subprocess.run(["sips", "-z", str(px), str(px), str(src), "--out", str(iconset / f"icon_{size}x{size}{'@2x' if scale == 2 else ''}.png")],
                           check=True, capture_output=True)
    subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(res / "AppIcon.icns")], check=True)
    shutil.rmtree(iconset)
    plist = app / "Contents" / "Info.plist"
    t = plist.read_text(encoding="utf-8")
    if "CFBundleIconFile" not in t:
        t = t.replace("</dict></plist>", "  <key>CFBundleIconFile</key><string>AppIcon</string>\n</dict></plist>")
        plist.write_text(t, encoding="utf-8")


def mac_dmg(dist, ver, out):
    if HOST != "mac":
        raise SystemExit("the .dmg is made on a Mac (hdiutil); the GitHub workflow does it on macos-latest")
    stage = find_stage(dist, "LingStationX-*-macos-*")
    if not stage or not (stage / "LingStationX.app").exists():
        raise SystemExit("no staged macOS folder in %s (python tools/build.py mac first)" % dist)
    arch = stage.name.rsplit("-", 1)[-1]
    app = stage / "LingStationX.app"
    mac_icns(app, ver)
    # ad-hoc signature: Apple Silicon refuses to run unsigned code; this is not a Developer ID signature (no notarization)
    subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(app)], check=True)
    out.mkdir(parents=True, exist_ok=True)
    dmg = out / f"{NAME}-{ver}-macos-{arch}.dmg"
    dmg.unlink(missing_ok=True)
    tmp = dist / "dmg-stage"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    # the bundle is copied with its attributes; `cp -R` keeps the executable bits and symlinks
    subprocess.run(["cp", "-R", str(app), str(tmp / "LingStationX.app")], check=True)
    (tmp / "Applications").symlink_to("/Applications")
    (tmp / "READ ME FIRST.txt").write_text(
        "LingStationX\n\nDrag LingStationX.app onto Applications.\n\n"
        "This build is not signed with an Apple Developer ID, so macOS asks before the first launch:\n"
        "  right-click LingStationX.app > Open > Open,   or in Terminal:\n"
        "  xattr -dr com.apple.quarantine /Applications/LingStationX.app\n\n"
        "LingStationX keeps its settings, projects and caches inside the app folder, so copy it to Applications as the user who will use it.\n",
        encoding="utf-8")
    subprocess.run(["hdiutil", "create", "-volname", "LingStationX", "-srcfolder", str(tmp), "-ov", "-format", "UDZO", str(dmg)], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    return dmg


# ── Linux ────────────────────────────────────────────────────────────────────
LAUNCHER = r"""#!/bin/sh
# LingStationX launcher. The program keeps its settings, projects and caches next to its executable, and /usr/lib/lingstationx is read-only
# for users, so every user gets a working folder: a copy of the executable, links to the read-only files and real folders for their own data.
SRC=/usr/lib/lingstationx
DATA="${LSX_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/LingStationX}"
VER="@VERSION@"
mkdir -p "$DATA" "$DATA/projects" "$DATA/cache" "$DATA/renders" "$DATA/assets/models" || exit 1
if [ "$(cat "$DATA/.installed" 2>/dev/null)" != "$VER" ] || [ ! -x "$DATA/LingStationX" ]; then
  cp -f "$SRC/LingStationX" "$DATA/LingStationX.new" && mv -f "$DATA/LingStationX.new" "$DATA/LingStationX" && chmod 755 "$DATA/LingStationX" || exit 1
  for d in ling instruments scripts library; do
    [ -e "$SRC/$d" ] && ln -sfn "$SRC/$d" "$DATA/$d"
  done
  for f in Ling.toml README.md LICENSE.txt; do
    [ -e "$SRC/$f" ] && ln -sf "$SRC/$f" "$DATA/$f"
  done
  for f in "$SRC"/assets/*; do
    n=$(basename "$f")
    [ "$n" = models ] && continue
    ln -sfn "$f" "$DATA/assets/$n"
  done
  echo "$VER" > "$DATA/.installed"
fi
cd "$DATA" && exec ./LingStationX "$@"
"""

DESKTOP = """[Desktop Entry]
Type=Application
Name=LingStationX
GenericName=Digital Audio Workstation
Comment=A DAW written in Ling: arranger, piano roll, AI song generation, Ling synths and effects
Exec=lingstationx
Icon=lingstationx
Terminal=false
Categories=AudioVideo;Audio;Midi;Sequencer;Music;
Keywords=daw;music;midi;synth;sequencer;ling;
StartupWMClass=LingStationX
"""

INSTALL_SH = r"""#!/bin/sh
# Installs LingStationX for the current user (no root): ~/.local/share/LingStationX, a `lingstationx` command and a menu entry.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
DEST="${LSX_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/LingStationX}"
mkdir -p "$DEST" "$HOME/.local/bin" "$HOME/.local/share/applications" "$HOME/.local/share/icons/hicolor/256x256/apps"
# keep the user's own folders when upgrading
for f in "$HERE"/*; do
  n=$(basename "$f")
  case "$n" in projects|cache|renders|install.sh|uninstall.sh) continue ;; esac
  rm -rf "$DEST/$n"
  cp -R "$f" "$DEST/$n"
done
mkdir -p "$DEST/projects" "$DEST/cache" "$DEST/renders" "$DEST/assets/models"
chmod 755 "$DEST/LingStationX"
cp "$HERE/uninstall.sh" "$DEST/uninstall.sh" 2>/dev/null || true
cp "$HERE/assets/icon.png" "$HOME/.local/share/icons/hicolor/256x256/apps/lingstationx.png" 2>/dev/null || true
printf '#!/bin/sh\ncd "%s" && exec ./LingStationX "$@"\n' "$DEST" > "$HOME/.local/bin/lingstationx"
chmod 755 "$HOME/.local/bin/lingstationx"
sed "s|^Exec=.*|Exec=$HOME/.local/bin/lingstationx|" "$HERE/lingstationx.desktop" > "$HOME/.local/share/applications/lingstationx.desktop"
echo "LingStationX installed in $DEST"
echo "Run it from the menu or with: lingstationx   (add ~/.local/bin to PATH if it is not there)"
"""

UNINSTALL_SH = r"""#!/bin/sh
# Removes LingStationX for the current user. Your projects are kept unless you pass --all.
DEST="${LSX_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/LingStationX}"
rm -f "$HOME/.local/bin/lingstationx" "$HOME/.local/share/applications/lingstationx.desktop" "$HOME/.local/share/icons/hicolor/256x256/apps/lingstationx.png"
if [ "$1" = "--all" ]; then
  rm -rf "$DEST"
  echo "Removed $DEST, projects included."
else
  for n in "$DEST"/*; do
    case "$(basename "$n")" in projects) ;; *) rm -rf "$n" ;; esac
  done
  echo "Removed the program; your projects are still in $DEST/projects (run with --all to delete them)."
fi
"""


def add_linux_install_scripts(folder):
    """install.sh / uninstall.sh / the .desktop file go into the portable Linux folder (and so into its .tar.gz)"""
    for name, text in (("install.sh", INSTALL_SH), ("uninstall.sh", UNINSTALL_SH), ("lingstationx.desktop", DESKTOP)):
        p = folder / name
        p.write_text(text, encoding="utf-8", newline="\n")
        if name.endswith(".sh"):
            os.chmod(p, 0o755)


def _tar_bytes(members):
    """a gzip'd tar of (path, bytes-or-None-for-dir, mode) with root ownership"""
    raw = io.BytesIO()
    mtime = int(os.environ.get("SOURCE_DATE_EPOCH", time.time()))
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.GNU_FORMAT) as tf:
        for path, data, mode in members:
            ti = tarfile.TarInfo(path)
            ti.uid = ti.gid = 0
            ti.uname = ti.gname = "root"
            ti.mtime = mtime
            ti.mode = mode
            if data is None:
                ti.type = tarfile.DIRTYPE
                tf.addfile(ti)
            elif isinstance(data, tuple) and data[0] == "link":
                ti.type = tarfile.SYMTYPE
                ti.linkname = data[1]
                tf.addfile(ti)
            else:
                ti.size = len(data)
                tf.addfile(ti, io.BytesIO(data))
    return gzip.compress(raw.getvalue(), 9, mtime=0)


def _ar(members):
    """a Debian package is an `ar` archive: debian-binary, control.tar.gz, data.tar.gz"""
    out = b"!<arch>\n"
    mtime = int(os.environ.get("SOURCE_DATE_EPOCH", time.time()))
    for name, data in members:
        hdr = f"{name:<16}{mtime:<12}{0:<6}{0:<6}{'100644':<8}{len(data):<10}`\n".encode("ascii")
        out += hdr + data + (b"\n" if len(data) % 2 else b"")
    return out


def linux_deb(dist, ver, out):
    larch = "aarch64" if platform.machine().lower() in ("arm64", "aarch64") else "x86_64"
    darch = "arm64" if larch == "aarch64" else "amd64"
    stage = find_stage(dist, f"LingStationX-*-linux-{larch}")
    if not stage or not (stage / "LingStationX").exists():
        raise SystemExit("no staged Linux folder in %s (python tools/build.py lin first)" % dist)
    out.mkdir(parents=True, exist_ok=True)
    # a Debian version: digits, dots, plus, tilde (a "+build" suffix is fine)
    dver = ver.replace("-", "~")
    members = []
    dirs = set()

    def need_dirs(path):
        parts = path.split("/")[:-1]
        for i in range(1, len(parts) + 1):
            d = "/".join(parts[:i])
            if d and d not in dirs:
                dirs.add(d)
                members.append((d + "/", None, 0o755))

    installed = 0
    base = "usr/lib/lingstationx/"
    for f in sorted(stage.rglob("*")):
        rel = f.relative_to(stage).as_posix()
        if f.is_dir():
            # the user's own folders are made in their working folder, not in the package
            if rel.split("/")[0] in ("projects", "cache", "renders") or rel == "assets/models":
                continue
            need_dirs(base + rel + "/x")
            continue
        if rel.split("/")[0] in ("install.sh", "uninstall.sh") or rel == "lingstationx.desktop":
            continue
        data = f.read_bytes()
        mode = 0o755 if rel == "LingStationX" else 0o644
        need_dirs(base + rel)
        members.append((base + rel, data, mode))
        installed += len(data)
    launcher = LAUNCHER.replace("@VERSION@", dver).encode()
    for path, data, mode in (
        ("usr/bin/lingstationx", launcher, 0o755),
        ("usr/share/applications/lingstationx.desktop", DESKTOP.encode(), 0o644),
        ("usr/share/pixmaps/lingstationx.png", (stage / "assets" / "icon.png").read_bytes(), 0o644),
        ("usr/share/doc/lingstationx/copyright", (stage / "LICENSE.txt").read_bytes() if (stage / "LICENSE.txt").exists() else b"Apache-2.0 OR MIT\n", 0o644),
    ):
        need_dirs(path)
        members.append((path, data, mode))
        installed += len(data)
    members.insert(0, ("./", None, 0o755))
    control = (
        f"Package: lingstationx\nVersion: {dver}\nSection: sound\nPriority: optional\nArchitecture: {darch}\n"
        f"Installed-Size: {installed // 1024 + 1}\nMaintainer: Ling Lin <taellinglin@gmail.com>\nHomepage: https://ling-lang.org\n"
        "Depends: libc6, libasound2 | libasound2t64, libudev1, libxkbcommon0, libx11-6\n"
        "Recommends: ffmpeg\nSuggests: libwayland-client0\n"
        "Description: LingStationX digital audio workstation\n"
        " A DAW written in the Ling language: arranger, piano roll, performance view, AI song generation with\n"
        " composition dials, Ling synths and effects (Articulator, OTT, Split Drive ...), lyrics fitting and a\n"
        " cloud studio. Each user's settings and projects live in ~/.local/share/LingStationX.\n"
    ).encode()
    postinst = b"#!/bin/sh\nset -e\nif command -v update-desktop-database >/dev/null 2>&1; then update-desktop-database -q /usr/share/applications || true; fi\nexit 0\n"
    ctl = _tar_bytes([("./", None, 0o755), ("./control", control, 0o644), ("./postinst", postinst, 0o755)])
    data = _tar_bytes([("./" + p if not p.startswith("./") else p, d, m) for p, d, m in members])
    deb = out / f"lingstationx_{dver}_{darch}.deb"
    deb.write_bytes(_ar([("debian-binary", b"2.0\n"), ("control.tar.gz", ctl), ("data.tar.gz", data)]))
    return deb


# ── driver ───────────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="+", choices=["win", "mac", "lin", "all"])
    ap.add_argument("--dist", default="dist")
    ap.add_argument("--build-id", default=os.environ.get("LSX_BUILD_ID", ""))
    a = ap.parse_args()
    dist = (ROOT / a.dist) if not Path(a.dist).is_absolute() else Path(a.dist)
    ver = version() + (f"+{a.build_id}" if a.build_id else "")
    out = dist / "installers"
    targets = ["win", "mac", "lin"] if "all" in a.targets else a.targets
    made, problems = [], []
    for t in targets:
        try:
            made.append({"win": win_installer, "mac": mac_dmg, "lin": linux_deb}[t](dist, ver, out))
        except SystemExit as e:
            problems.append(f"{t}: {e}")
        except subprocess.CalledProcessError as e:
            problems.append(f"{t}: {e}")
    for m in made:
        log(f"{m.name}  {m.stat().st_size / 1e6:.1f} MB")
    for p in problems:
        print("skipped / failed:", p)
    sys.exit(1 if problems and "all" not in a.targets else 0)


if __name__ == "__main__":
    main()
