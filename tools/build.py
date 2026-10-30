#!/usr/bin/env python3
"""LingStationX build script: every platform from one command.

    python tools/build.py win          Windows x64: portable folder + zip            (Windows host)
    python tools/build.py lin          Linux x86_64: portable folder + tar.gz        (Linux host, or Docker on Windows / macOS)
    python tools/build.py mac          macOS: .app bundle + zip                      (macOS host only)
    python tools/build.py web          WebAssembly bundle, dist/web                  (any host with wasm-pack)
    python tools/build.py lingos-x86   LingOS x86_64 live ISO with LingStationX in the desktop     (needs ../LingOS)
    python tools/build.py lingos-pi5   LingOS for the Raspberry Pi 5: kernel8.img + FAT32 boot image (needs ../LingOS)
    python tools/build.py all          everything this host can build; what it cannot is reported, not failed

Options
    --out DIR         output folder (default: dist)
    --features LIST   features of the ling crate inside the desktop launchers: llm (default: the in-process Qwen helper),
                      llm,llm-cuda, or none (fastest build, AI off)
    --ling PATH       the ling compiler (default: $LING_BIN, else ../ling/target/release/ling[.exe])
    --build-ling      cargo build --release --bin ling --bin lingc in ../ling first
    --installer       after win: tools/make_installer.ps1 -SkipBuild (Inno Setup, the models in assets/models)
    --installers      after each desktop target: its installer (tools/installers.py: Windows setup.exe, macOS .dmg, Linux .deb)
    --build-id ID     appended to the version as +ID in every file name (the weekly builds pass the date)
    --no-docker       never fall back to Docker (lin on Windows / macOS, LingOS packaging without a WSL distro)
    --clean           remove .ling-build and the platform folders under --out first

What each target runs
    win / lin / mac   `ling build . --platform <p>` with LING_APP_INTERP=ling: a small native launcher that runs ling/main.ling on
                      the interpreter from the folder it sits in. The folder is then staged (ling/, instruments/, assets/, library/,
                      scripts/, Ling.toml, README, LICENSE, empty projects/ cache/ renders/ assets/models/) and archived.
                      On a Windows or macOS host, lin builds inside Docker (tools/docker/linux-builder.Dockerfile) with the Ling
                      compiler compiled in the container; mac has no cross path and needs a Mac (or the GitHub workflow).
    web               `ling build . --platform web` (lingc webgl + wasm-pack). The wasm runtime has no DAW engine yet: ling-daw and
                      the px_* / daw_* builtins are native-only in the Ling repo, so the bundle carries the whole UI program but
                      stops at the first engine call. It is the deliverable the web edition will need, not a playable DAW today.
    lingos-x86        the four LingOS x86_64 kernels (kernel/x86_64, -installer, -installer-gui, -wm; the wm one bundles this
                      checkout as a built-in app, see its Ling.toml) with `ling build --platform kernel`, then LingOS's
                      live/build-iso-x86_64.sh (grub-mkrescue) in a WSL distro that has the tools, natively on Linux, or in Docker.
    lingos-pi5        kernel/rpi-lingstation with `ling build --platform rpi` (LingOS desktop + LingStationX), then
                      live/build-sdcard-rpi.sh (mtools) the same way. config.txt already carries the Pi 5 settings (os_check=0,
                      pciex4_reset=0, 32-bit framebuffer, HDMI audio).

Layout it expects (override with LING_HOME / LINGOS_HOME):
    ../ling     the Ling repo, branch lingstationx, built: cargo build --release --bin ling --bin lingc
    ../LingOS   the LingOS repo (its kernel/x86_64-wm and kernel/rpi-lingstation point at ../LingStationX)
"""
import argparse
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
NAME = "ling-station"  # [spirit] name in Ling.toml: the file name `ling build` gives the launcher
HOST = {"Windows": "win", "Linux": "lin", "Darwin": "mac"}.get(platform.system(), platform.system().lower())
LING_ROOT = Path(os.environ.get("LING_HOME") or ROOT.parent / "ling")
LINGOS_ROOT = Path(os.environ.get("LINGOS_HOME") or ROOT.parent / "LingOS")
LINUX_IMAGE = "lingstationx-linux-builder"
PACK_IMAGE = "lingstationx-lingos-pack"
# crates outside the Ling repo that its ling-kernel member depends on (next to ../ling)
KERNEL_SIBLINGS = ["bring-browser", "horizon-browser", "ling-messenger"]
ALL_TARGETS = ["win", "lin", "mac", "web", "lingos-x86", "lingos-pi5"]


class BuildError(Exception):
    """the target was attempted and failed"""


class Skip(Exception):
    """the target cannot be built on this host (the message says where it can)"""


def log(msg):
    print(f"==> {msg}", flush=True)


def run(cmd, cwd=None, env=None, check=True, capture=False):
    cmd = [str(c) for c in cmd]
    log(" ".join(cmd) + (f"   (in {cwd})" if cwd else ""))
    r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=capture, text=capture)
    if check and r.returncode != 0:
        raise BuildError(f"{cmd[0]} exited with {r.returncode}")
    return r


def have(tool):
    return shutil.which(tool) is not None


def version():
    m = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "Ling.toml").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "0.0.0"


def ling_bin(args):
    p = args.ling or os.environ.get("LING_BIN") or str(LING_ROOT / "target" / "release" / ("ling.exe" if HOST == "win" else "ling"))
    p = Path(p)
    if not p.exists():
        raise BuildError(f"ling compiler not found at {p}: build it (cd {LING_ROOT}; cargo build --release --bin ling --bin lingc), "
                         f"pass --ling, or set LING_BIN")
    return p


def ling_env(extra=None):
    env = os.environ.copy()
    env["LING_HOME"] = str(LING_ROOT)
    for k, v in (extra or {}).items():
        if v is None:
            env.pop(k, None)
        else:
            env[k] = v
    return env


def app_features(args):
    f = (args.features or "llm").strip()
    return None if f in ("", "none", "off") else f


def prep_build_dir():
    # a kernel / LingOS build leaves build-std settings and a custom target spec in the shared wrapper project
    # (.ling-build/ling-station); a desktop or web build after it must not inherit them
    d = ROOT / ".ling-build" / NAME
    shutil.rmtree(d / ".cargo", ignore_errors=True)
    try:
        (d / "x86_64-lingos.json").unlink()
    except FileNotFoundError:
        pass


def ling_build(args, platform_name, out, extra_env=None):
    prep_build_dir()
    run([ling_bin(args), "build", ".", "--platform", platform_name, "--out", out], cwd=ROOT, env=ling_env(extra_env))


# ── staging: the folder the launcher runs from ───────────────────────────────
def copy_tree(src, dst):
    shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def stage(exe_src, dest, exe_name):
    """the portable folder: launcher + everything the program reads next to it (mirrors tools/make_portable.ps1)"""
    if not exe_src.exists():
        raise BuildError(f"launcher not found at {exe_src}")
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    shutil.copy2(exe_src, dest / exe_name)
    if HOST != "win":
        os.chmod(dest / exe_name, 0o755)
    for d in ("ling", "instruments", "scripts", "library"):
        if (ROOT / d).is_dir():
            copy_tree(ROOT / d, dest / d)
    (dest / "assets").mkdir()
    for f in ("font.ttf", "icon.png", "startup.wav"):
        if (ROOT / "assets" / f).exists():
            shutil.copy2(ROOT / "assets" / f, dest / "assets" / f)
    for d in ("fonts", "lexicon", "recipes", "soundfonts", "templates"):
        if (ROOT / "assets" / d).is_dir():
            copy_tree(ROOT / "assets" / d, dest / "assets" / d)
    for f in ("Ling.toml", "README.md"):
        shutil.copy2(ROOT / f, dest / f)
    if (ROOT / "tools" / "LICENSE.txt").exists():
        shutil.copy2(ROOT / "tools" / "LICENSE.txt", dest / "LICENSE.txt")
    for d in ("projects", "cache", "renders", "assets/models"):
        (dest / d).mkdir(parents=True, exist_ok=True)
    return dest


def archive(folder, fmt):
    out = shutil.make_archive(str(folder), fmt, root_dir=folder.parent, base_dir=folder.name)
    mb = sum(p.stat().st_size for p in folder.rglob("*") if p.is_file()) / 1e6
    log(f"{folder.name}: {mb:.0f} MB, archive {Path(out).name}")
    return Path(out)


# ── desktop targets ──────────────────────────────────────────────────────────
def build_win(args, out, ver):
    if HOST != "win":
        raise Skip("the Windows launcher is built on Windows (or by the GitHub workflow, windows-latest)")
    env = {"LING_APP_INTERP": "ling", "LING_APP_FEATURES": app_features(args),
           # a static C runtime: no Visual C++ redistributable on the user's machine (as tools/make_installer.ps1 does)
           "RUSTFLAGS": "-C target-feature=+crt-static"}
    ling_build(args, "win", out, env)
    dest = stage(out / "windows" / f"{NAME}.exe", out / f"LingStationX-{ver}-win64", "LingStationX.exe")
    made = [dest, archive(dest, "zip")]
    if args.installers:
        import installers
        made.append(installers.win_installer(out, ver, out / "installers"))
    if args.installer:
        if out.resolve() != (ROOT / "dist").resolve():
            raise BuildError("--installer reads dist/windows/ling-station.exe: run it with the default --out")
        run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ROOT / "tools" / "make_installer.ps1",
             "-SkipBuild", "-Ling", ling_bin(args)], cwd=ROOT)
        made.append(ROOT / "dist" / "installer")
    return made


def docker_ok(args):
    if args.no_docker or not have("docker"):
        return False
    return subprocess.run(["docker", "info"], capture_output=True).returncode == 0


def build_lin(args, out, ver):
    if HOST == "lin":
        ling_build(args, "lin", out, {"LING_APP_INTERP": "ling", "LING_APP_FEATURES": app_features(args)})
    elif docker_ok(args):
        build_lin_docker(args, out)
    else:
        raise Skip("Linux: build on Linux, or install Docker (Docker Desktop) for the container build; or use the GitHub workflow")
    larch = "aarch64" if platform.machine().lower() in ("arm64", "aarch64") else "x86_64"   # an ARM64 Linux runner builds the aarch64 package
    dest = stage(out / "linux" / NAME, out / f"LingStationX-{ver}-linux-{larch}", "LingStationX")
    import installers
    installers.add_linux_install_scripts(dest)
    made = [dest, archive(dest, "gztar")]
    if args.installers:
        made.append(installers.linux_deb(out, ver, out / "installers"))
    return made


def build_lin_docker(args, out):
    """the Ling compiler and the launcher are compiled inside tools/docker/linux-builder.Dockerfile; cargo's caches live on named volumes"""
    log("Linux build in Docker (first run compiles the Ling compiler in the container: expect 10 minutes or more)")
    run(["docker", "build", "-t", LINUX_IMAGE, "-f", ROOT / "tools" / "docker" / "linux-builder.Dockerfile", ROOT / "tools" / "docker"])
    try:
        rel = out.resolve().relative_to(ROOT.resolve())
        out_in, extra_mount = "/lsx/" + rel.as_posix(), []
    except ValueError:
        out_in, extra_mount = "/out", ["-v", f"{out.resolve()}:/out"]
    feats = app_features(args)
    # the Ling workspace's ling-kernel member reads sibling crates by path (../../../<name> from crates/ling-kernel = / in the
    # container): cargo loads every member's manifest, so they must be there even though the desktop launcher does not use them
    for sib in KERNEL_SIBLINGS:
        if (LING_ROOT.parent / sib).is_dir():
            extra_mount += ["-v", f"{(LING_ROOT.parent / sib).resolve()}:/{sib}"]
    script = " && ".join([
        "cd /ling",
        "CARGO_TARGET_DIR=/cache/ling-target cargo build --release --bin ling",
        "cd /lsx",
        "rm -rf .ling-build/ling-station/.cargo .ling-build/ling-station/x86_64-lingos.json",
        "LING_HOME=/ling LING_APP_INTERP=ling " + (f"LING_APP_FEATURES={feats} " if feats else "")
        + f"CARGO_TARGET_DIR=/cache/app-target /cache/ling-target/release/ling build . --platform lin --out {out_in}",
    ])
    run(["docker", "run", "--rm",
         "-v", f"{LING_ROOT.resolve()}:/ling", "-v", f"{ROOT.resolve()}:/lsx",
         "-v", "lingstationx-cargo-registry:/usr/local/cargo/registry", "-v", "lingstationx-rustup:/usr/local/rustup",
         "-v", "lingstationx-cache:/cache", *extra_mount, LINUX_IMAGE, "bash", "-c", script])


def build_mac(args, out, ver):
    if HOST != "mac":
        raise Skip("macOS: there is no cross-compile path for the native launcher (Cocoa / CoreAudio); run this script on a Mac "
                   "or use the GitHub workflow (macos-latest)")
    ling_build(args, "mac", out, {"LING_APP_INTERP": "ling", "LING_APP_FEATURES": app_features(args)})
    # the architecture is in the name: Apple Silicon and Intel builds are published side by side
    arch = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "x86_64"
    folder = out / f"LingStationX-{ver}-macos-{arch}"
    shutil.rmtree(folder, ignore_errors=True)
    app = folder / "LingStationX.app"
    # the launcher runs from its own folder, so the program's files sit next to it inside the bundle
    stage(out / "macos" / NAME, app / "Contents" / "MacOS", "LingStationX")
    (app / "Contents" / "Info.plist").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
        '<plist version="1.0"><dict>\n'
        '  <key>CFBundleName</key><string>LingStationX</string>\n'
        '  <key>CFBundleDisplayName</key><string>LingStationX</string>\n'
        '  <key>CFBundleIdentifier</key><string>org.ling-lang.lingstationx</string>\n'
        f'  <key>CFBundleVersion</key><string>{ver.split("+")[0]}</string>\n'
        f'  <key>CFBundleShortVersionString</key><string>{ver.split("+")[0]}</string>\n'
        '  <key>CFBundleExecutable</key><string>LingStationX</string>\n'
        '  <key>CFBundlePackageType</key><string>APPL</string>\n'
        '  <key>NSHighResolutionCapable</key><true/>\n'
        '  <key>NSMicrophoneUsageDescription</key><string>LingStationX records audio tracks and vocals.</string>\n'
        '</dict></plist>\n', encoding="utf-8")
    import installers
    installers.mac_icns(app, ver)
    made = [folder]
    if args.installers:
        made.append(installers.mac_dmg(out, ver, out / "installers"))
    made.append(archive(folder, "zip"))
    return made


# ── web ──────────────────────────────────────────────────────────────────────
def build_web(args, out, ver):
    ling = ling_bin(args)
    lingc = ling.parent / ("lingc.exe" if HOST == "win" else "lingc")
    if not lingc.exists():
        raise BuildError(f"lingc not found next to ling ({lingc}): cd {LING_ROOT}; cargo build --release --bin lingc")
    if not have("wasm-pack"):
        raise BuildError("wasm-pack not found: cargo install wasm-pack (and rustup target add wasm32-unknown-unknown)")
    ling_build(args, "web", out)
    log("web: the bundle carries the UI program; the wasm runtime in the Ling repo has no ling-daw / px_* builtins yet, "
        "so it stops at the first engine call (see the header of this script)")
    return [out / "web"]


# ── LingOS ───────────────────────────────────────────────────────────────────
def lingos_root():
    if not (LINGOS_ROOT / "live" / "build-iso-x86_64.sh").exists():
        raise Skip(f"LingOS checkout not found at {LINGOS_ROOT} (clone https://github.com/taellinglin/LingOS next to this folder, "
                   f"or set LINGOS_HOME)")
    return LINGOS_ROOT


def check_bundle(manifest):
    """the LingOS kernel's bundle_app must point at THIS checkout, or the image carries some other LingStationX"""
    text = manifest.read_text(encoding="utf-8")
    m = re.search(r'^bundle_app\s*=\s*"[^:"]+:([^"]+)"', text, re.M)
    if not m:
        # the newer manifests list their built-in apps as tables:  [app.lingstation]  entry = "../../../LingStationX/ling/main.ling"
        m = re.search(r'^\[app\.lingstation\][^\[]*?^entry\s*=\s*"([^"]+)"', text, re.M | re.S)
    if not m:
        raise BuildError(f"{manifest} has no bundle_app line or [app.lingstation] table: it would not include LingStationX")
    target = (manifest.parent / m.group(1)).resolve()
    if target != (ROOT / "ling" / "main.ling").resolve():
        log(f"WARNING: {manifest.name} bundles {target}, not this checkout ({ROOT})")


def wsl_distros():
    r = subprocess.run(["wsl", "-l", "-q"], capture_output=True)
    raw = r.stdout
    text = raw.decode("utf-16-le", "ignore") if b"\x00" in raw else raw.decode("utf-8", "ignore")
    return [d.strip() for d in text.splitlines() if d.strip() and "docker-desktop" not in d]


def wsl_with(tools):
    """a WSL distro that has every tool (LingOS's own scripts are written for WSL)"""
    if HOST != "win" or not have("wsl"):
        return None
    probe = " && ".join(f"command -v {t} >/dev/null" for t in tools)
    for d in wsl_distros():
        if subprocess.run(["wsl", "-d", d, "--", "bash", "-c", probe], capture_output=True).returncode == 0:
            return d
    return None


def run_lingos_script(args, lr, script_name, tools):
    """run one of LingOS's live/*.sh packagers: natively on Linux, in a WSL distro that has the tools, or in the packaging container"""
    script = lr / "live" / script_name
    if HOST == "lin":
        run(["bash", script])
        return
    distro = wsl_with(tools)
    if distro:
        # forward slashes: the WSL command line drops backslashes before wslpath sees them
        r = subprocess.run(["wsl", "-d", distro, "--", "wslpath", "-a", str(script).replace("\\", "/")], capture_output=True, text=True)
        wsl_path = r.stdout.strip()
        if r.returncode != 0 or not wsl_path:
            raise BuildError(f"wslpath could not map {script} in {distro}: {r.stderr.strip()}")
        run(["wsl", "-d", distro, "--", "bash", wsl_path])
        return
    if docker_ok(args):
        run(["docker", "build", "-t", PACK_IMAGE, "-f", ROOT / "tools" / "docker" / "lingos-pack.Dockerfile", ROOT / "tools" / "docker"])
        run(["docker", "run", "--rm", "-v", f"{lr.resolve()}:/lingos", PACK_IMAGE, "bash", f"/lingos/live/{script_name}"])
        return
    raise BuildError(f"{script_name} needs {', '.join(tools)}: a WSL distro with them (Arch: pacman -S grub xorriso mtools nasm), "
                     f"Docker, or run this script on Linux")


def build_lingos_x86(args, out, ver):
    lr = lingos_root()
    ling = ling_bin(args)
    check_bundle(lr / "kernel" / "x86_64-wm" / "Ling.toml")
    # the ISO's GRUB menu lists all four (Live desktop with LingStationX, Install GUI / text, Rescue)
    for k in ("x86_64", "x86_64-installer", "x86_64-installer-gui", "x86_64-wm"):
        run([ling, "build", lr / "kernel" / k, "--platform", "kernel", "--out", lr / "dist"], env=ling_env())
    run_lingos_script(args, lr, "build-iso-x86_64.sh", ["grub-mkrescue", "xorriso", "nasm", "objcopy", "python3"])
    iso = lr / "dist" / "lingos-x86_64.iso"
    if not iso.exists():
        raise BuildError(f"{iso} was not written")
    dest = out / "lingos-x86_64"
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(iso, dest / f"LingStationX-{ver}-lingos-x86_64.iso")
    shutil.copy2(lr / "dist" / "kernel" / "lingos-wm-x86_64", dest / "lingos-wm-x86_64.elf")
    (dest / "README.txt").write_text(
        f"LingStationX {ver} - LingOS edition, x86_64\n\n"
        "LingStationX-*.iso  bootable BIOS / GRUB live ISO: the LingOS desktop with LingStationX in Applications > Sound & Video\n"
        "lingos-wm-x86_64.elf  the same desktop kernel on its own (Multiboot2): qemu-system-x86_64 -kernel lingos-wm-x86_64.elf -m 1024\n\n"
        "Try the ISO:  LingOS/live/run-qemu-x86_64.ps1 (Windows, via WSL) or live/run-qemu-x86_64.sh; VirtualBox: attach it as an\n"
        "optical drive in BIOS (not EFI) mode. Write it to a USB stick with Rufus / dd to boot real hardware.\n", encoding="utf-8")
    return [dest]


def build_lingos_pi5(args, out, ver):
    lr = lingos_root()
    ling = ling_bin(args)
    manifest = lr / "kernel" / "rpi-lingstation" / "Ling.toml"
    if not manifest.exists():
        raise BuildError(f"{manifest} not found (the LingOS checkout is older than the LingStation Pi kernel)")
    check_bundle(manifest)
    if not (have("llvm-objcopy") or have("objcopy") or have("aarch64-none-elf-objcopy")):
        raise BuildError("kernel8.img needs llvm-objcopy (install LLVM, or rustup component add llvm-tools and put its bin on PATH)")
    run([ling, "build", manifest.parent, "--platform", "rpi", "--out", lr / "dist"], env=ling_env())
    run_lingos_script(args, lr, "build-sdcard-rpi.sh", ["mformat", "mcopy"])
    dest = out / "lingos-pi5"
    dest.mkdir(parents=True, exist_ok=True)
    for src, name in ((lr / "dist" / "rpi" / "kernel8.img", "kernel8.img"), (lr / "live" / "config.txt", "config.txt"),
                      (lr / "dist" / "lingos-rpi-boot.img", f"LingStationX-{ver}-lingos-pi5-boot.img"),
                      (lr / "dist" / "rpi" / "lingos-lingstation-rpi", "lingos-lingstation-rpi.elf")):
        if not src.exists():
            raise BuildError(f"{src} was not written")
        shutil.copy2(src, dest / name)
    (dest / "README.txt").write_text(
        f"LingStationX {ver} - LingOS edition, Raspberry Pi 5 (aarch64, bare metal)\n\n"
        "SD card: a FAT32 boot partition with kernel8.img and config.txt on it is all the Pi 5 needs (its EEPROM bootloader loads\n"
        "them; config.txt has os_check=0 and device_tree= so the firmware boots a bare-metal image, pciex4_reset=0 so the RP1\n"
        "south bridge - USB, Ethernet - is reachable, a 32-bit framebuffer and HDMI audio). Pi 3 / 4 also need the firmware blobs\n"
        "(bootcode.bin, start*.elf, fixup*.dat) from the Raspberry Pi Foundation's firmware repo on the same partition.\n"
        "LingStationX-*-boot.img  the FAT32 partition image with those two files: dd it onto the card's first partition.\n"
        "lingos-lingstation-rpi.elf  the ELF the image was flattened from.\n\n"
        "QEMU has no Pi 5 model; LingOS/live/run-qemu-rpi.sh boots kernel8.img on the raspi3b machine (serial console only).\n",
        encoding="utf-8")
    return [dest]


BUILDERS = {"win": build_win, "lin": build_lin, "mac": build_mac, "web": build_web,
            "lingos-x86": build_lingos_x86, "lingos-pi5": build_lingos_pi5}


def clean(out):
    for d in [ROOT / ".ling-build"] + [out / p for p in ("windows", "linux", "macos", "web", "kernel", "lingos-x86_64", "lingos-pi5")]:
        if d.exists():
            log(f"removing {d}")
            shutil.rmtree(d)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="+", choices=ALL_TARGETS + ["all"])
    ap.add_argument("--out", default="dist")
    ap.add_argument("--features", default="llm")
    ap.add_argument("--ling")
    ap.add_argument("--build-ling", action="store_true")
    ap.add_argument("--installer", action="store_true")
    ap.add_argument("--installers", action="store_true")
    ap.add_argument("--build-id", default=os.environ.get("LSX_BUILD_ID", ""))
    ap.add_argument("--no-docker", action="store_true")
    ap.add_argument("--clean", action="store_true")
    args = ap.parse_args()
    out = (ROOT / args.out) if not Path(args.out).is_absolute() else Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    everything = "all" in args.targets
    targets = ALL_TARGETS if everything else list(dict.fromkeys(args.targets))
    ver = version() + (f"+{args.build_id}" if args.build_id else "")
    log(f"LingStationX {ver} on {platform.system()} {platform.machine()}: {' '.join(targets)} -> {out}")
    if args.clean:
        clean(out)
    if args.build_ling:
        run(["cargo", "build", "--release", "--bin", "ling", "--bin", "lingc"], cwd=LING_ROOT)

    results = []
    for t in targets:
        t0 = time.time()
        try:
            made = BUILDERS[t](args, out, ver)
            results.append((t, "built", ", ".join(str(p.relative_to(ROOT) if p.is_relative_to(ROOT) else p) for p in made), time.time() - t0))
        except Skip as e:
            results.append((t, "skipped", str(e), time.time() - t0))
        except BuildError as e:
            results.append((t, "FAILED", str(e), time.time() - t0))
    print()
    print("target       status   time     result")
    for t, status, what, dt in results:
        print(f"{t:<12} {status:<8} {dt / 60:5.1f} m  {what}")
    failed = any(s == "FAILED" for _, s, _, _ in results)
    missing = (not everything) and any(s == "skipped" for _, s, _, _ in results)
    sys.exit(1 if failed or missing else 0)


if __name__ == "__main__":
    main()
