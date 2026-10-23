# Packaging box for the LingOS images (used by tools/build.py lingos-x86 / lingos-pi5 when no WSL distro has the tools).
# LingOS's own live/build-iso-x86_64.sh needs grub-mkrescue + xorriso + nasm + objcopy + python3 (the disk-boot payload) and
# live/build-sdcard-rpi.sh needs mtools; the kernels themselves are compiled on the host by ling.exe, only the wrapping happens here.
# Build it once:  docker build -t lingstationx-lingos-pack -f tools/docker/lingos-pack.Dockerfile tools/docker
FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    grub-pc-bin \
    grub-common \
    xorriso \
    mtools \
    nasm \
    binutils \
    python3 \
    dosfstools \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /lingos
