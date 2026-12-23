#!/bin/bash
# Run inside OrbStack machine `aosp` after vm-sync-twrp.sh has finished.
# Copies the device tree from the Mac into the source tree and builds recovery.img.
set -euo pipefail

PROJ=/mnt/mac/Users/hieuduongit/Data/Projects/poco-x8s/twrp-darwin
SRC="${TWRP_SRC:-$HOME/twrp}"
OUT_DIR="$PROJ/out"

cd "$SRC"
mkdir -p device/xiaomi
rsync -a --delete "$PROJ/device/xiaomi/darwin/" device/xiaomi/darwin/

export ALLOW_MISSING_DEPENDENCIES=true
export USE_CCACHE=1
export CCACHE_EXEC="$(command -v ccache)"
export CCACHE_DIR="$HOME/.ccache"
ccache -M 20G >/dev/null

set +u
source build/envsetup.sh
lunch twrp_darwin
set -u

m recoveryimage -j"$(nproc)"

mkdir -p "$OUT_DIR"
stamp=$(date +%Y%m%d-%H%M)
cp out/target/product/darwin/recovery.img "$OUT_DIR/twrp-darwin-$stamp.img"
echo "Built: $OUT_DIR/twrp-darwin-$stamp.img"
