#!/usr/bin/env python3
"""LingStationX complete downloads: the program + every instrument, preset, template, script plugin, the sample pack and all the
AI models, one archive per platform, ready for the studio.linglin.art download page.

    python tools/make_bundles.py --release DIR --out DIR [--build-id 20261125] [--only win,mac,lin-x64,lin-arm64]

--release   a folder holding a weekly release's assets (gh release download weekly-YYYYMMDD -R taellinglin/LingStationX):
            LingStationX-<ver>+<id>-win64.zip, -macos-arm64.zip, -macos-x86_64.zip, -linux-x86_64.tar.gz, -linux-aarch64.tar.gz
--out       where the bundles and SHA256SUMS-complete go (the site's downloads folder)

The program archives are copied entry by entry (Unix modes, the .app layout and symlinks survive; nothing is extracted on Windows)
and the AI payload is added:
    assets/models/     Qwen3 0.6B Q8, 1.7B Q8, 4B Q4_K_M + tokenizer.json (Settings > AI, Ask Qwen, AI Song, lyrics, Derive...)
    models/whisper/small/  faster-whisper small (File > Transcribe Vocals, AI Song speech to text)
    models/rvc/        hubert_base.pt + rmvpe.pt (the native Voice Skin engine) and the NyxAdlinneSings voice
    models/singtts/    the SingTTS singing model (onnx)
    samples/           the LingStationX sample pack
    LICENSES/          the licences of everything above
Windows also gets RVC/ (RVC WebUI with its own Python: training, the Python Voice Skin engine, and the Python SingTTS runs on).
macOS: the .apps are ad-hoc signed, so nothing is written inside them here; the bundle is macOS/<both apps> + Models/ (found by the
app from ../../../../Models) + AI/ and "Install AI models.command", which copies the rest into the app after it is in place.
"""
import argparse
import hashlib
import io
import os
import re
import stat
import sys
import tarfile
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USB = ROOT / "dist" / "USB"
HF_WHISPER = Path.home() / ".cache/huggingface/hub/models--Systran--faster-whisper-small/snapshots"

QWEN = ["Qwen3-0.6B-Q8_0.gguf", "Qwen3-1.7B-Q8_0.gguf", "Qwen3-4B-Q4_K_M.gguf", "tokenizer.json"]
STORE_EXT = {".gguf", ".pt", ".pth", ".bin", ".onnx", ".npz", ".zip", ".gz", ".xz", ".7z", ".wv", ".ogg", ".mp3", ".flac",
             ".png", ".jpg", ".jpeg", ".webp", ".whl"}
# script fixes newer than the weekly build: the RVC folder / SingTTS Python fall back to the bundled RVC/
OVERRIDES = ["ling/rvc.ling", "ling/singer.ling"]


def log(m):
    print(f"==> {m}", flush=True)


def files_under(src: Path, rel: str, skip=("__pycache__",)):
    """(archive path, disk path) for every file under src, archive paths under rel"""
    out = []
    for dp, dns, fns in os.walk(src):
        dns[:] = [d for d in dns if d not in skip]
        for f in fns:
            p = Path(dp) / f
            out.append((rel + "/" + p.relative_to(src).as_posix(), p))
    return sorted(out)


def whisper_dir():
    snaps = sorted(HF_WHISPER.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)
    for s in snaps:
        if (s / "model.bin").exists():
            return s
    sys.exit(f"faster-whisper small not found under {HF_WHISPER}")


def whisper_files(rel):
    s = whisper_dir()
    # the snapshot holds symlinks into blobs/: open() follows them
    return [(f"{rel}/{n}", (s / n)) for n in ("config.json", "model.bin", "tokenizer.json", "vocabulary.txt") if (s / n).exists()]


def notes_files():
    """generated text files: (archive path, bytes)"""
    whisper = ("faster-whisper small (Systran/faster-whisper-small, a CTranslate2 conversion of OpenAI Whisper small)\n"
               "MIT License - Copyright (c) 2022 OpenAI; conversion by SYSTRAN.\n"
               "https://huggingface.co/Systran/faster-whisper-small  https://github.com/openai/whisper/blob/main/LICENSE\n")
    nyx = ("NyxAdlinneSings.pth - an RVC v2 voice model made for LingStationX by Ling Lin.\n"
           "Use it in LingStationX with Edit > Voice Skin.\n")
    return [("LICENSES/Whisper-small-MIT.txt", whisper.encode()), ("LICENSES/NyxAdlinneSings-voice.txt", nyx.encode())]


def ai_payload(prefix, with_qwen=True):
    """(archive path, disk path) of the AI models, sample pack and licences, under prefix ('' or 'X/')"""
    items = []
    if with_qwen:
        items += [(f"{prefix}assets/models/{n}", ROOT / "assets/models" / n) for n in QWEN]
    items += whisper_files(f"{prefix}models/whisper/small")
    for n in ("hubert_base.pt", "NyxAdlinneSings.pth", "README.txt"):
        items.append((f"{prefix}models/rvc/{n}", ROOT / "models/rvc" / n))
    items.append((f"{prefix}models/rvc/rmvpe.pt", USB / "RVC/rmvpe.pt"))
    items += files_under(ROOT / "models/singtts", f"{prefix}models/singtts")
    items += files_under(ROOT / "samples", f"{prefix}samples")
    return items


def licences(prefix):
    items = files_under(USB / "LICENSES", f"{prefix}LICENSES")
    items.append((f"{prefix}LICENSES/SingTTS-NOTE.txt", ROOT / "models/singtts/LICENSE_NOTE.txt"))
    return items


def readme(platform, ver):
    common = f"""LingStationX {ver} - complete download ({platform})
{'=' * (40 + len(platform) + len(ver))}

Everything LingStationX needs, in one archive: the program, all the instruments
and presets, the project templates, the script plugins (scripts/), the sample
pack, and every AI model, so the AI features work offline on this computer:

  Qwen3 0.6B / 1.7B / 4B   Ask Qwen, AI Song, lyrics, Derive, the import producer
                           (Settings > AI chooses the model; 1.7B is the default)
  Whisper small            File > Transcribe Vocals, speech to text in AI Song
  RVC (HuBERT + RMVPE)     Edit > Voice Skin, with the NyxAdlinneSings voice
  SingTTS                  Sing Track > SingTTS

Website, updates and the online studio: https://studio.linglin.art
Register: Help > Register LingStationX, with the license file from your
account page on the site.
"""
    if platform.startswith("Windows"):
        return common + """
Windows 10 / 11 (64-bit)
------------------------
Unzip the whole folder somewhere you can write to (for example Documents or
D:\\LingStationX - not Program Files: projects, settings and caches are kept
next to the program) and double-click LingStationX.exe.

RVC\\ is RVC WebUI (Mangio-RVC-Fork) with its own Python. LingStationX finds it
by itself: Voice Skin's Python engine and SingTTS run on it, and
"RVC\\Start RVC WebUI.bat" starts the web UI for training your own voices. Put trained
voices (Name.pth + its .index) in models\\rvc.

An NVIDIA graphics card makes the AI faster; everything also runs on the
processor.
"""
    if platform.startswith("Linux"):
        return common + """
Linux
-----
Unpack the archive and run ./LingStationX from its folder (or ./install.sh to
install it into ~/.local/share/LingStationX with a menu entry and a
`lingstationx` command; it copies the models too). Needs OpenGL and
ALSA / PulseAudio / PipeWire.

SingTTS runs on a Python with onnxruntime, numpy, scipy, soundfile and pyyaml:
    pip install -r models/singtts/requirements.txt
The RVC Voice Skin uses the built-in engine and needs no Python.
"""
    return common + """
macOS (Apple Silicon and Intel)
-------------------------------
macOS/ holds both builds: "LingStationX (Apple Silicon).app" and
"LingStationX (Intel).app". They are not notarized yet: the first time,
right-click the app and choose Open.

Run it from this folder and it finds the Qwen models in Models/ by itself.
To install: drag the app for your Mac to Applications, then double-click
"Install AI models.command" here. It copies the Qwen, Whisper, RVC and SingTTS
models and the sample pack into the app (and clears the download quarantine).
You can run it again after updating the app.

SingTTS needs a Python with onnxruntime, numpy, scipy, soundfile and pyyaml
(pip3 install -r <app>/Contents/MacOS/models/singtts/requirements.txt).
"""


MAC_INSTALL = r"""#!/bin/sh
# LingStationX: copy the AI models and the sample pack of this download into the installed app(s).
# Looks for the apps in /Applications, ~/Applications and this folder's macOS/.
HERE=$(cd "$(dirname "$0")" && pwd)
found=0
for app in "/Applications/LingStationX.app" "/Applications/LingStationX (Apple Silicon).app" "/Applications/LingStationX (Intel).app" \
           "$HOME/Applications/LingStationX.app" "$HOME/Applications/LingStationX (Apple Silicon).app" "$HOME/Applications/LingStationX (Intel).app" \
           "$HERE/macOS/LingStationX (Apple Silicon).app" "$HERE/macOS/LingStationX (Intel).app"; do
    [ -d "$app/Contents/MacOS" ] || continue
    found=1
    dst="$app/Contents/MacOS"
    echo "Installing the AI models into $app ..."
    mkdir -p "$dst/assets/models" "$dst/models" "$dst/samples"
    cp -R "$HERE/Models/." "$dst/assets/models/" || exit 1
    cp -R "$HERE/AI/models/." "$dst/models/" || exit 1
    cp -R "$HERE/AI/samples/." "$dst/samples/" || exit 1
    xattr -dr com.apple.quarantine "$app" 2>/dev/null
done
if [ $found = 0 ]; then
    echo "LingStationX.app was not found. Drag it to Applications first, then run this again."
    exit 1
fi
echo "Done. Start LingStationX and the AI features are ready."
"""


# ── writers ────────────────────────────────────────────────────────────────────
class ZipOut:
    def __init__(self, path):
        self.z = zipfile.ZipFile(path, "w", allowZip64=True)
        self.names = set()

    def _type(self, name):
        return zipfile.ZIP_STORED if Path(name).suffix.lower() in STORE_EXT else zipfile.ZIP_DEFLATED

    def add_file(self, name, disk, mode=0o644):
        if name in self.names:
            return
        self.names.add(name)
        st = os.stat(disk)
        zi = zipfile.ZipInfo(name, time.localtime(st.st_mtime)[:6])
        zi.compress_type = self._type(name)
        zi.external_attr = ((stat.S_IFREG | mode) & 0xFFFF) << 16
        with open(disk, "rb") as src, self.z.open(zi, "w", force_zip64=st.st_size > 0x7FFF0000) as dst:
            while True:
                b = src.read(1 << 22)
                if not b:
                    break
                dst.write(b)

    def add_bytes(self, name, data, mode=0o644):
        if name in self.names:
            return
        self.names.add(name)
        zi = zipfile.ZipInfo(name, time.localtime()[:6])
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = ((stat.S_IFREG | mode) & 0xFFFF) << 16
        self.z.writestr(zi, data)

    def copy_from(self, src_zip, rename, replace=()):
        """copy every entry of src_zip whose renamed path is not None, keeping its attributes (modes, symlinks)"""
        with zipfile.ZipFile(src_zip) as s:
            for zi in s.infolist():
                new = rename(zi.filename)
                if new is None or new in self.names or new in replace:
                    continue
                self.names.add(new)
                nz = zipfile.ZipInfo(new, zi.date_time)
                nz.external_attr, nz.create_system, nz.compress_type = zi.external_attr, zi.create_system, zi.compress_type
                if zi.is_dir():
                    self.z.writestr(nz, b"")
                    continue
                with s.open(zi) as src, self.z.open(nz, "w", force_zip64=zi.file_size > 0x7FFF0000) as dst:
                    while True:
                        b = src.read(1 << 22)
                        if not b:
                            break
                        dst.write(b)

    def close(self):
        self.z.close()


class TarOut:
    def __init__(self, path):
        self.t = tarfile.open(path, "w:gz", compresslevel=6, format=tarfile.PAX_FORMAT)
        self.names = set()

    def add_file(self, name, disk, mode=0o644):
        if name in self.names:
            return
        self.names.add(name)
        st = os.stat(disk)
        ti = tarfile.TarInfo(name)
        ti.size, ti.mtime, ti.mode = st.st_size, int(st.st_mtime), mode
        with open(disk, "rb") as f:
            self.t.addfile(ti, f)

    def add_bytes(self, name, data, mode=0o644):
        if name in self.names:
            return
        self.names.add(name)
        ti = tarfile.TarInfo(name)
        ti.size, ti.mtime, ti.mode = len(data), int(time.time()), mode
        self.t.addfile(ti, io.BytesIO(data))

    def copy_from(self, src_tar, rename, replace=()):
        with tarfile.open(src_tar, "r:gz") as s:
            for ti in s:
                new = rename(ti.name)
                if new is None or new in self.names or new in replace:
                    continue
                self.names.add(new)
                ti.name = new
                if ti.islnk():
                    ti.linkname = rename(ti.linkname) or ti.linkname
                self.t.addfile(ti, s.extractfile(ti) if ti.isreg() else None)

    def close(self):
        self.t.close()


def prefix_rename(old_top, new_top):
    def r(name):
        name = name.replace("\\", "/")
        if name == old_top or name == old_top + "/":
            return new_top + "/"
        if name.startswith(old_top + "/"):
            return new_top + name[len(old_top):]
        return None
    return r


def find_asset(rel_dir, pattern):
    c = sorted(rel_dir.glob(pattern))
    if not c:
        sys.exit(f"missing {pattern} in {rel_dir}")
    return c[-1]


def add_common(w, top, ver, platform, with_qwen=True):
    for name, disk in ai_payload(top + "/", with_qwen):
        w.add_file(name, disk)
    for name, disk in licences(top + "/"):
        w.add_file(name, disk)
    for name, data in notes_files():
        w.add_bytes(top + "/" + name, data)
    w.add_bytes(top + "/README-COMPLETE.txt", readme(platform, ver).replace("\n", "\r\n" if platform.startswith("Windows") else "\n").encode())


def build_win(rel, out, ver):
    src = find_asset(rel, "LingStationX-*-win64.zip")
    top = f"LingStationX-{ver}-windows-x64-complete"
    dst = out / f"{top}.zip"
    log(f"{dst.name} from {src.name}")
    w = ZipOut(dst.with_suffix(".part"))
    replace = {f"{top}/{o}" for o in OVERRIDES}
    w.copy_from(src, prefix_rename(src.stem, top), replace)
    for o in OVERRIDES:
        w.add_file(f"{top}/{o}", ROOT / o)
    add_common(w, top, ver, "Windows x64")
    # RVC WebUI with its Python (no scratch folders' contents)
    for name, disk in files_under(USB / "RVC", f"{top}/RVC", skip=("__pycache__", "TEMP", "audio-outputs")):
        w.add_file(name, disk)
    bat = ['@echo off', 'cd /d "%~dp0"', 'runtime\\python.exe infer-web.py --pycmd runtime\\python.exe --port 7897', 'pause', '']
    w.add_bytes(f"{top}/RVC/Start RVC WebUI.bat", "\r\n".join(bat).encode())
    for d in ("TEMP", "audio-outputs"):
        w.add_bytes(f"{top}/RVC/{d}/.keep", b"")
    w.close()
    os.replace(dst.with_suffix(".part"), dst)
    return dst


def build_lin(rel, out, ver, arch):
    src = find_asset(rel, f"LingStationX-*-linux-{arch}.tar.gz")
    top = f"LingStationX-{ver}-linux-{arch}-complete"
    dst = out / f"{top}.tar.gz"
    log(f"{dst.name} from {src.name}")
    w = TarOut(out / f"{top}.part")
    w.copy_from(src, prefix_rename(src.name[: -len(".tar.gz")], top), {f"{top}/{o}" for o in OVERRIDES})
    for o in OVERRIDES:
        w.add_file(f"{top}/{o}", ROOT / o)
    add_common(w, top, ver, f"Linux {arch}")
    w.close()
    os.replace(out / f"{top}.part", dst)
    return dst


def build_mac(rel, out, ver):
    arm = find_asset(rel, "LingStationX-*-macos-arm64.zip")
    intel = find_asset(rel, "LingStationX-*-macos-x86_64.zip")
    top = f"LingStationX-{ver}-macos-complete"
    dst = out / f"{top}.zip"
    log(f"{dst.name} from {arm.name} + {intel.name}")
    w = ZipOut(dst.with_suffix(".part"))
    w.copy_from(arm, prefix_rename(arm.stem + "/LingStationX.app", f"{top}/macOS/LingStationX (Apple Silicon).app"))
    w.copy_from(intel, prefix_rename(intel.stem + "/LingStationX.app", f"{top}/macOS/LingStationX (Intel).app"))
    for n in QWEN:
        w.add_file(f"{top}/Models/{n}", ROOT / "assets/models" / n)
    for name, disk in ai_payload(f"{top}/AI/", with_qwen=False):
        w.add_file(name, disk)
    for name, disk in licences(top + "/"):
        w.add_file(name, disk)
    for name, data in notes_files():
        w.add_bytes(top + "/" + name, data)
    w.add_bytes(f"{top}/README-COMPLETE.txt", readme("macOS", ver).encode())
    w.add_bytes(f"{top}/Install AI models.command", MAC_INSTALL.encode(), mode=0o755)
    w.close()
    os.replace(dst.with_suffix(".part"), dst)
    return dst


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--build-id", default=os.environ.get("LSX_BUILD_ID", time.strftime("%Y%m%d")))
    ap.add_argument("--only", default="win,mac,lin-x64,lin-arm64")
    a = ap.parse_args()
    m = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "Ling.toml").read_text(encoding="utf-8"), re.M)
    ver = f"{m.group(1)}+{a.build_id}"
    a.out.mkdir(parents=True, exist_ok=True)
    for p in [ROOT / "assets/models" / n for n in QWEN] + [USB / "RVC/rmvpe.pt", ROOT / "models/rvc/NyxAdlinneSings.pth"]:
        if not p.exists():
            sys.exit(f"missing {p}")
    jobs = {"win": lambda: build_win(a.release, a.out, ver), "mac": lambda: build_mac(a.release, a.out, ver),
            "lin-x64": lambda: build_lin(a.release, a.out, ver, "x86_64"), "lin-arm64": lambda: build_lin(a.release, a.out, ver, "aarch64")}
    made = []
    for k in a.only.split(","):
        t0 = time.time()
        p = jobs[k.strip()]()
        log(f"  {p.name}: {p.stat().st_size / 1e9:.2f} GB in {time.time() - t0:.0f} s")
        made.append(p)
    with open(a.out / "SHA256SUMS-complete", "a", encoding="utf-8", newline="\n") as f:
        for p in made:
            f.write(f"{sha256(p)}  {p.name}\n")
    log("done")


if __name__ == "__main__":
    main()
