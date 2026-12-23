#!/bin/bash
# Run inside OrbStack machine `aosp` (Ubuntu 24.04 x86_64).
# Syncs the TWRP-Test minimal manifest (Android 16 base) to ~/twrp.
set -euo pipefail

SRC="${TWRP_SRC:-$HOME/twrp}"
BRANCH="${TWRP_BRANCH:-twrp-16.0}"
JOBS="${JOBS:-$(nproc)}"

if [[ "$(uname -m)" != "x86_64" ]]; then
  echo "Need Linux x86_64, got $(uname -m)." >&2
  exit 1
fi

sudo apt-get update -qq
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
  git-core gnupg flex bison build-essential zip unzip curl zlib1g-dev \
  libc6-dev-i386 x11proto-core-dev libx11-dev lib32z1-dev libgl1-mesa-dev \
  libxml2-utils xsltproc fontconfig repo python3 python-is-python3 rsync \
  lz4 zstd bc cpio ccache git-lfs

git config --global user.name  >/dev/null || git config --global user.name  "twrp-builder"
git config --global user.email >/dev/null || git config --global user.email "twrp-builder@localhost"
git config --global color.ui false

mkdir -p "$SRC"
cd "$SRC"
if [[ ! -d .repo ]]; then
  repo init --depth=1 --no-repo-verify \
    -u https://github.com/TWRP-Test/platform_manifest_twrp_aosp.git -b "$BRANCH"
fi

for i in 1 2 3; do
  if repo sync -c -j"$JOBS" --force-sync --no-clone-bundle --no-tags --optimized-fetch --prune; then
    echo "repo sync OK"
    du -sh "$SRC"
    exit 0
  fi
  echo "repo sync attempt $i failed, retrying" >&2
  sleep 10
done
exit 1
