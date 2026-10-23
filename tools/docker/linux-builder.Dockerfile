# Linux build box for LingStationX (used by tools/build.py lin on a Windows or macOS host).
# The same system packages the Ling repo's CI installs (minifb wants X11 / Wayland headers, cpal wants ALSA, ling-mic wants udev).
# The Ling compiler is built INSIDE this container from the checkout mounted at /ling, with cargo's registry and target folders on
# named volumes so the second run is incremental.  Build it once:  docker build -t lingstationx-linux-builder -f tools/docker/linux-builder.Dockerfile tools/docker
FROM rust:1-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
    pkg-config \
    libasound2-dev \
    libudev-dev \
    libxkbcommon-dev \
    libwayland-dev \
    libx11-dev \
    libxi-dev \
    libxcursor-dev \
    libxrandr-dev \
    libgl1-mesa-dev \
    xorg-dev \
    clang \
    cmake \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# the Ling repo pins its toolchain in rust-toolchain.toml; rustup installs it on first use (kept on the rustup volume)
ENV RUSTUP_HOME=/usr/local/rustup CARGO_HOME=/usr/local/cargo
WORKDIR /lsx
