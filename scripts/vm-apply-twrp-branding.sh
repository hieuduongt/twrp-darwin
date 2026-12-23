#!/bin/bash
# Run inside OrbStack machine `aosp` (invoked by vm-build-twrp.sh).
# Rebrands the GUI2 recovery UI from "YARP" to "TWRP": display strings and
# the boot splash logo, which also carries the build credit line.
# Idempotent; safe to run on every build.
set -euo pipefail

PROJ="${PROJ:-/mnt/mac/Users/hieuduongit/Data/Projects/poco-x8s/twrp-darwin}"
SRC="${TWRP_SRC:-$HOME/twrp}"
GUI2="$SRC/bootable/recovery/gui2"
SPLASH="$GUI2/image/splash"
PATCH="$PROJ/patches/gui2-splash"

# --- Splash logo: swap letter slices (internal filenames stay yarp_*,
# only the artwork changes).
cp "$PATCH/twrp_t.png" "$SPLASH/yarp_y.png"
cp "$PATCH/twrp_w.png" "$SPLASH/yarp_a.png"
cp "$PATCH/twrp_bottom.png" "$SPLASH/yarp_bottom.png"
# Credit caption replaces the old "Based on TWRP" slice, centred (x=593).
cp "$PATCH/twrp_caption.png" "$SPLASH/yarp_based.png"
sed -i '/^based /d' "$SPLASH/layout.txt"
echo "based 213 888" >> "$SPLASH/layout.txt"
# W slice is larger than the A slice it replaces; keep its centre fixed.
sed -i 's/^a .*/a 310 401/' "$SPLASH/layout.txt"

# --- Display strings in the GUI2 sources.
grep -rl "YARP" "$GUI2" --include="*.cpp" --include="*.hpp" --include="*.h" \
  | xargs -r sed -i 's/YARP/TWRP/g' || true
# Credit line as the home page summary under the TWRP title.
sed -i 's/create_page_scaffold(page_kind::HOME, true, "TWRP", "",/create_page_scaffold(page_kind::HOME, true, "TWRP", "Build for darwin by HieuDuongIT",/' \
  "$GUI2/gui2.cpp"

echo "TWRP branding applied (splash + strings)"
grep -rn "YARP" "$GUI2" --include="*.cpp" --include="*.hpp" || echo "no YARP strings left"
grep -m1 "Build for darwin" "$GUI2/gui2.cpp" || echo "WARNING: credit line not applied"
