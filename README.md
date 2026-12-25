# TWRP for POCO X8s (`darwin`)

**[English](#english) | [Tiếng Việt](#tiếng-việt)**

---

<a name="english"></a>
## English

Build scripts, custom TWRP splash branding (`Build for darwin by HieuDuongIT`), and TWRP 16.0 device tree for **POCO X8s** (`darwin`, model `2609CPC5FG`).

- **Download prebuilt image:** [GitHub Releases](https://github.com/hieuduongt/twrp-darwin/releases)
- **Standalone TWRP device tree:** [hieuduongt/twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin) (`twrp-16.0`)
- **AOSP / petalOS device tree:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin) (`petal-23.2`)

### Device Specifications

| Spec | Details |
|---|---|
| SoC | Qualcomm Snapdragon SM7750 (`sun` platform, `kera` vendor variant) |
| Stock Base | Android 16 / HyperOS 3 (`OS3.0.308.0.WETMIXM`), vendor SDK 35 |
| Kernel | GKI `6.6.118-android15-8` |
| Partitions | A/B, Virtual A/B (LZ4), dynamic `super` (13,690,208,256 bytes) |
| Recovery | Dedicated 100 MB `recovery` partition, header v4, ramdisk-only |
| Encryption | FBE v2 + metadata, wrappedkey, QTI KeyMint + Thales eSE Weaver |
| Display | 1220×2656, 520 dpi, `panel0-backlight` (max 16383) |
| Touch | Synaptics THP (`synaptics_tcm2.ko`, `xiaomi_touch.ko`) |
| Haptics | `fs3002_haptic.ko` + `qcom-hv-haptics.ko` |

### Repository Structure

- `device/xiaomi/darwin/` — TWRP device tree (mirrored to [twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin))
- `patches/gui2-splash/` — Custom TWRP splash generator (`Build for darwin by HieuDuongIT`)
- `scripts/vm-sync-twrp.sh` — Syncs [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`)
- `scripts/vm-apply-twrp-branding.sh` — Replaces default GUI2 YARP branding with TWRP
- `scripts/vm-build-twrp.sh` — Copies the device tree, applies branding, and builds `recovery.img`

### Build

```bash
bash scripts/vm-sync-twrp.sh   # first time only
bash scripts/vm-build-twrp.sh
```

### Flashing

Bootloader must be unlocked. Flash to the active `recovery` slot:

```bash
adb reboot bootloader
fastboot getvar current-slot
fastboot flash recovery_<slot> twrp-darwin-20261224-0251.img   # e.g. recovery_a or recovery_b
fastboot reboot recovery
```

To restore stock recovery:

```bash
fastboot flash recovery_<slot> stock_recovery.img
```

### Verified Status

- [x] Boot, Display, Backlight (`panel0-backlight`)
- [x] Touch (`touch_report`) & Vibrator (`vibratorfeature`)
- [x] `/data` Decryption (FBE v2 / wrappedkey via KeyMint + Gatekeeper + Thales eSE Weaver)
- [x] ADB, MTP, Sideload, Fastbootd, Flashing, USB-OTG
- [ ] Wi-Fi in TWRP (disabled for now)

---

<a name="tiếng-việt"></a>
## Tiếng Việt

Bộ script build, branding TWRP tuỳ chỉnh (`Build for darwin by HieuDuongIT`) và device tree TWRP 16.0 cho **POCO X8s** (`darwin`, mã máy `2609CPC5FG`).

- **Tải file `.img` đã build sẵn:** [GitHub Releases](https://github.com/hieuduongt/twrp-darwin/releases)
- **Device tree TWRP tách riêng:** [hieuduongt/twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin) (`twrp-16.0`)
- **Device tree AOSP / petalOS:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin) (`petal-23.2`)

### Thông số thiết bị

| Mục | Chi tiết |
|---|---|
| SoC | Qualcomm Snapdragon SM7750 (nền tảng `sun`, biến thể vendor `kera`) |
| ROM gốc tham chiếu | Android 16 / HyperOS 3 (`OS3.0.308.0.WETMIXM`), vendor SDK 35 |
| Kernel | GKI `6.6.118-android15-8` |
| Phân vùng | A/B, Virtual A/B (nén LZ4), dynamic `super` (13.690.208.256 byte) |
| Recovery | Phân vùng `recovery` riêng 100 MB, header v4, chỉ chứa ramdisk |
| Mã hoá | FBE v2 + metadata, wrappedkey, KeyMint QTI + Weaver/StrongBox Thales eSE |
| Màn hình | 1220×2656, 520 dpi, `panel0-backlight` (max 16383) |
| Cảm ứng | Synaptics THP (`synaptics_tcm2.ko`, `xiaomi_touch.ko`) |
| Rung | `fs3002_haptic.ko` + `qcom-hv-haptics.ko` |

### Cấu trúc thư mục

- `device/xiaomi/darwin/` — Device tree TWRP (đồng bộ sang [twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin))
- `patches/gui2-splash/` — Bộ tạo splash TWRP (`Build for darwin by HieuDuongIT`)
- `scripts/vm-sync-twrp.sh` — Sync source [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`)
- `scripts/vm-apply-twrp-branding.sh` — Đổi branding GUI2 từ YARP sang TWRP
- `scripts/vm-build-twrp.sh` — Chép device tree vào source, áp dụng branding và build `recovery.img`

### Hướng dẫn Build

```bash
bash scripts/vm-sync-twrp.sh   # chỉ cần chạy lần đầu
bash scripts/vm-build-twrp.sh
```

### Hướng dẫn Flash

Yêu cầu đã mở khoá bootloader. Flash vào phân vùng `recovery` của slot đang chạy:

```bash
adb reboot bootloader
fastboot getvar current-slot
fastboot flash recovery_<slot> twrp-darwin-20261224-0251.img   # ví dụ recovery_a hoặc recovery_b
fastboot reboot recovery
```

Khôi phục recovery gốc:

```bash
fastboot flash recovery_<slot> stock_recovery.img
```

### Trạng thái đã kiểm chứng trên máy thật

- [x] Boot ổn định, hiển thị, chỉnh độ sáng (`panel0-backlight`)
- [x] Cảm ứng (`touch_report`) & rung (`vibratorfeature`)
- [x] Giải mã `/data` bằng PIN/mật khẩu (FBE v2/wrappedkey qua KeyMint + Gatekeeper + Weaver eSE)
- [x] ADB, MTP, Sideload, Fastbootd, Flashing, USB-OTG
- [ ] Wi-Fi trong TWRP (hiện đang tắt)
