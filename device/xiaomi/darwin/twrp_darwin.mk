#
# Copyright (C) 2025 The Android Open Source Project
#
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/xiaomi/darwin

# Inherit from device.mk configuration
$(call inherit-product, $(DEVICE_PATH)/device.mk)

## Device identifier
PRODUCT_DEVICE := darwin
PRODUCT_NAME := twrp_darwin
PRODUCT_BRAND := POCO
PRODUCT_MODEL := POCO X8s
PRODUCT_MANUFACTURER := Xiaomi

PRODUCT_GMS_CLIENTID_BASE := android-xiaomi

# Theme
TW_STATUS_ICONS_ALIGN := center
