# TWRP for POCO X8s (`darwin`)

**[English](#english) | [Tiếng Việt](#tiếng-việt)**

---

<a name="english"></a>
## English

TWRP 16.0 recovery for **POCO X8s** (`darwin`, model `2609CPC5FG`): device tree, splash assets and build scripts.

- **Prebuilt images:** [Releases](https://github.com/hieuduongt/twrp-darwin/releases)
- **TWRP device tree:** [hieuduongt/twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin) (`twrp-16.0`)
- **AOSP / petalOS device tree:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin) (`petal-23.2`)

### Device specifications

| Spec | Details |
|---|---|
| SoC | Qualcomm Snapdragon SM7750 (`sun` platform) |
| Android | 16 (HyperOS 3), vendor SDK 35 |
| Kernel | GKI `6.6.118-android15-8` |
| Partitions | A/B, Virtual A/B (LZ4), dynamic `super` |
| Recovery | Dedicated 100 MB `recovery` partition, boot header v4, ramdisk only |
| Encryption | FBE v2 + metadata, wrappedkey, QTI KeyMint, Thales eSE Weaver |
| Display | 1220×2656, 520 dpi |
| Touch | Synaptics THP |

### Repository layout

| Path | Contents |
|---|---|
| `device/xiaomi/darwin/` | TWRP device tree |
| `patches/gui2-splash/` | Splash screen assets and generator |
| `scripts/vm-sync-twrp.sh` | Syncs [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`) |
| `scripts/vm-apply-twrp-branding.sh` | Applies the splash assets to the TWRP source |
| `scripts/vm-build-twrp.sh` | Copies the device tree into the source and builds `recovery.img` |

### Build

```bash
bash scripts/vm-sync-twrp.sh   # first time only
bash scripts/vm-build-twrp.sh
```

### Installation

Requires an unlocked bootloader. Flash to the `recovery` partition of the active slot:

```bash
adb reboot bootloader
fastboot getvar current-slot
fastboot flash recovery_<slot> twrp-darwin-<date>.img   # recovery_a or recovery_b
fastboot reboot recovery
```

### Features

- [x] Display, backlight, touch
- [x] Vibrator
- [x] `/data` decryption
- [x] ADB, MTP, sideload
- [x] Fastbootd
- [x] Flashing
- [x] USB-OTG
- [ ] Wi-Fi

---

<a name="tiếng-việt"></a>
## Tiếng Việt

TWRP 16.0 recovery cho **POCO X8s** (`darwin`, mã máy `2609CPC5FG`): device tree, tài nguyên splash và script build.

- **File `.img` build sẵn:** [Releases](https://github.com/hieuduongt/twrp-darwin/releases)
- **Device tree TWRP:** [hieuduongt/twrp_device_xiaomi_darwin](https://github.com/hieuduongt/twrp_device_xiaomi_darwin) (`twrp-16.0`)
- **Device tree AOSP / petalOS:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin) (`petal-23.2`)

### Thông số thiết bị

| Mục | Chi tiết |
|---|---|
| SoC | Qualcomm Snapdragon SM7750 (nền tảng `sun`) |
| Android | 16 (HyperOS 3), vendor SDK 35 |
| Kernel | GKI `6.6.118-android15-8` |
| Phân vùng | A/B, Virtual A/B (LZ4), dynamic `super` |
| Recovery | Phân vùng `recovery` riêng 100 MB, boot header v4, chỉ chứa ramdisk |
| Mã hoá | FBE v2 + metadata, wrappedkey, KeyMint QTI, Weaver Thales eSE |
| Màn hình | 1220×2656, 520 dpi |
| Cảm ứng | Synaptics THP |

### Cấu trúc repo

| Đường dẫn | Nội dung |
|---|---|
| `device/xiaomi/darwin/` | Device tree TWRP |
| `patches/gui2-splash/` | Tài nguyên và công cụ tạo màn hình splash |
| `scripts/vm-sync-twrp.sh` | Sync source [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`) |
| `scripts/vm-apply-twrp-branding.sh` | Áp dụng tài nguyên splash vào source TWRP |
| `scripts/vm-build-twrp.sh` | Chép device tree vào source và build `recovery.img` |

### Build

```bash
bash scripts/vm-sync-twrp.sh   # chỉ chạy lần đầu
bash scripts/vm-build-twrp.sh
```

### Cài đặt

Yêu cầu bootloader đã mở khoá. Flash vào phân vùng `recovery` của slot đang chạy:

```bash
adb reboot bootloader
fastboot getvar current-slot
fastboot flash recovery_<slot> twrp-darwin-<date>.img   # recovery_a hoặc recovery_b
fastboot reboot recovery
```

### Tính năng

- [x] Hiển thị, độ sáng, cảm ứng
- [x] Rung
- [x] Giải mã `/data`
- [x] ADB, MTP, sideload
- [x] Fastbootd
- [x] Flash
- [x] USB-OTG
- [ ] Wi-Fi
