# TWRP Device Tree for POCO X8s (`darwin`)

**[English](#english) | [Tiếng Việt](#tiếng-việt)**

---

<a name="english"></a>
## English

Standalone TWRP 16.0 device tree for **POCO X8s** (`darwin`, model `2609CPC5FG`, Snapdragon SM7750 / `sun` platform).

- **Prebuilt releases & build scripts:** [hieuduongt/twrp-darwin](https://github.com/hieuduongt/twrp-darwin)
- **AOSP / petalOS device tree:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin)
- **Reference tree:** [YuKongA/twrp_device_xiaomi_sm8750_thales](https://github.com/YuKongA/twrp_device_xiaomi_sm8750_thales)

### Features

- [x] ADB
- [x] Decryption (FBE v2 / wrappedkey — KeyMint + Gatekeeper + Thales eSE Weaver)
- [x] Display & Backlight (`panel0-backlight`)
- [x] Fastbootd
- [x] Flashing
- [x] MTP
- [x] Sideload
- [x] Touch (`synaptics_tcm2` / `xiaomi_touch`)
- [x] USB-OTG
- [x] Vibrator (`fs3002_haptic` / `qcom-hv-haptics`)
- [ ] WLAN

### Build

1. Sync [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (`twrp-16.0`).
2. Clone this repository into `device/xiaomi/darwin`:

```bash
git clone -b twrp-16.0 https://github.com/hieuduongt/twrp_device_xiaomi_darwin.git device/xiaomi/darwin
```

3. Build `recovery.img`:

```bash
export ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh
lunch twrp_darwin
m recoveryimage -j$(nproc)
```

---

<a name="tiếng-việt"></a>
## Tiếng Việt

Device tree TWRP 16.0 độc lập cho **POCO X8s** (`darwin`, mã máy `2609CPC5FG`, Snapdragon SM7750 / nền tảng `sun`).

- **Bản build sẵn (Releases) & script build:** [hieuduongt/twrp-darwin](https://github.com/hieuduongt/twrp-darwin)
- **Device tree AOSP / petalOS:** [hieuduongt/android_device_xiaomi_darwin](https://github.com/hieuduongt/android_device_xiaomi_darwin)
- **Cây tham chiếu:** [YuKongA/twrp_device_xiaomi_sm8750_thales](https://github.com/YuKongA/twrp_device_xiaomi_sm8750_thales)

### Tính năng

- [x] ADB
- [x] Giải mã `/data` (FBE v2 / wrappedkey — KeyMint + Gatekeeper + Thales eSE Weaver)
- [x] Màn hình & đèn nền (`panel0-backlight`)
- [x] Fastbootd
- [x] Flash ROM / IMG
- [x] MTP
- [x] ADB Sideload
- [x] Cảm ứng (`synaptics_tcm2` / `xiaomi_touch`)
- [x] USB-OTG
- [x] Rung (`fs3002_haptic` / `qcom-hv-haptics`)
- [ ] Wi-Fi

### Hướng dẫn Build

1. Sync source từ [TWRP-Test/platform_manifest_twrp_aosp](https://github.com/TWRP-Test/platform_manifest_twrp_aosp) (nhánh `twrp-16.0`).
2. Clone repo này vào `device/xiaomi/darwin`:

```bash
git clone -b twrp-16.0 https://github.com/hieuduongt/twrp_device_xiaomi_darwin.git device/xiaomi/darwin
```

3. Build `recovery.img`:

```bash
export ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh
lunch twrp_darwin
m recoveryimage -j$(nproc)
```
