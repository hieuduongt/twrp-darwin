# TWRP cho POCO X8s (`darwin`)

## Thiết bị

| | |
|---|---|
| SoC | Snapdragon SM7750, nền tảng `sun`, biến thể vendor `kera` |
| Android | 16 (HyperOS 3, `OS3.0.308.0.WETMIXM`), vendor SDK 35 |
| Kernel | GKI `6.6.118-android15-8` |
| Phân vùng | A/B, Virtual A/B (nén LZ4), dynamic `super` 13 690 208 256 byte |
| Recovery | phân vùng `recovery` riêng 100 MB, header v4, **chỉ ramdisk** (kernel lấy từ `boot`) |
| Mã hoá | FBE v2 + metadata, wrappedkey, KeyMint QTI + Weaver/StrongBox Thales eSE |
| Màn hình | 1220×2656, 520 dpi, `panel0-backlight` |
| Cảm ứng | Synaptics THP (`synaptics_tcm2.ko`, `xiaomi_touch.ko`) |
| Rung | `fs3002_haptic.ko` (i2c `4-0076`) + `qcom-hv-haptics.ko` |

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `device/xiaomi/darwin` | Device tree TWRP (sửa ở đây) |
| `reference/sm8750_thales` | Cây gốc tham chiếu: [YuKongA/twrp_device_xiaomi_sm8750_thales](https://github.com/YuKongA/twrp_device_xiaomi_sm8750_thales) |
| `stock/` | Ảnh gốc trích từ OTA: `recovery`, `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vendor`, `odm`, `vendor_dlkm`, `system_dlkm`, `modem` |
| `stock/recovery-ramdisk/` | Ramdisk recovery gốc đã giải nén |
| `scripts/vm-sync-twrp.sh` | Sync source TWRP (manifest `twrp-16.0`) vào `~/twrp` trong VM |
| `scripts/vm-build-twrp.sh` | Chép device tree vào source và build `recovery.img` |
| `out/` | `recovery.img` đã build |

Trong VM `aosp`: `~/twrp` là source TWRP, `~/darwin-dump/{vendor,odm,vendor_dlkm,system_dlkm,modem}` là vendor gốc đã giải nén (dùng để lấy blob).

## Build

```bash
orb -m aosp
bash /mnt/mac/Users/hieuduongit/Data/Projects/poco-x8s/twrp-darwin/scripts/vm-sync-twrp.sh   # chỉ lần đầu
bash /mnt/mac/Users/hieuduongit/Data/Projects/poco-x8s/twrp-darwin/scripts/vm-build-twrp.sh
```

## Thử trên máy

Bootloader phải mở khoá. Ảnh TWRP không chứa kernel (giống recovery gốc), nên `fastboot boot` không dùng được trực tiếp. Bản `out/twrp-darwin-testboot-20261224.img` là cùng ramdisk đó cộng thêm kernel gốc, chỉ để boot thử từ RAM mà không ghi phân vùng nào:

```bash
adb reboot bootloader
fastboot boot out/twrp-darwin-testboot-20261224.img
```

`fastboot boot` không được thì flash vào phân vùng `recovery` của slot đang chạy; `stock/recovery.img` là bản để khôi phục:

```bash
adb reboot bootloader
fastboot getvar current-slot
fastboot flash recovery_b out/twrp-darwin-<stamp>.img   # đổi _b theo current-slot
fastboot reboot recovery
# khôi phục:
fastboot flash recovery_b stock/recovery.img
```

## Cần kiểm tra trên máy thật

- Độ sáng tối đa: `cat /sys/class/backlight/panel0-backlight/max_brightness` (đang đặt 2047; vendor có cấu hình 8191).
- Cảm ứng: `touch_report` là binary của cây tham chiếu chạy trên `libtouchreport*.so` của darwin. Nếu không chạm được, xem `logcat` / `dmesg | grep -i syna`.
- Rung: `/sys/bus/i2c/drivers/fs_haptic/4-0076` có tồn tại không.
- Giải mã `/data`: xem `/tmp/recovery.log` cho `qseecomd`, `keymint`, `weaver`.
- Wi‑Fi trong TWRP đang tắt (chưa xác định module `qca_cld3_*` của darwin).
