# TWRP device tree for POCO X8s (`darwin`)

**[English](#english) | [Tiếng Việt](#tiếng-việt)**

---

<a name="english"></a>
## English

TWRP 16.0 device tree for **POCO X8s** (`darwin`, model `2609CPC5FG`, Snapdragon SM7750).

- **Prebuilt images and build scripts:** [hieuduongt/twrp-darwin](https://github.com/hieuduongt/twrp-darwin)
- **AOSP / petalOS device tree:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin)

### Features

- [x] ADB
- [x] Decryption
- [x] Display
- [x] Fastbootd
- [x] Flashing
- [x] MTP
- [x] Sideload
- [x] Touch
- [x] USB-OTG
- [x] Vibrator
- [ ] WLAN

### Build

1. Sync [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`).
2. Clone this repository into `device/xiaomi/darwin`:

```bash
git clone -b twrp-16.0 https://github.com/hieuduongt/twrp_device_xiaomi_darwin.git device/xiaomi/darwin
```

3. Build:

```bash
export ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh
lunch twrp_darwin
m recoveryimage
```

---

<a name="tiếng-việt"></a>
## Tiếng Việt

Device tree TWRP 16.0 cho **POCO X8s** (`darwin`, mã máy `2609CPC5FG`, Snapdragon SM7750).

- **File `.img` build sẵn và script build:** [hieuduongt/twrp-darwin](https://github.com/hieuduongt/twrp-darwin)
- **Device tree AOSP / petalOS:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin)

### Tính năng

- [x] ADB
- [x] Giải mã dữ liệu
- [x] Hiển thị
- [x] Fastbootd
- [x] Flash
- [x] MTP
- [x] Sideload
- [x] Cảm ứng
- [x] USB-OTG
- [x] Rung
- [ ] Wi-Fi

### Build

1. Sync source [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (nhánh `twrp-16.0`).
2. Clone repo này vào `device/xiaomi/darwin`:

```bash
git clone -b twrp-16.0 https://github.com/hieuduongt/twrp_device_xiaomi_darwin.git device/xiaomi/darwin
```

3. Build:

```bash
export ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh
lunch twrp_darwin
m recoveryimage
```
