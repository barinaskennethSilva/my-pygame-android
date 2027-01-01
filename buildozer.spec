[app]
title = Car game
package.name = cargame
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,txt
version = 0.1

# Pure pygame app: no kivy needed (pyjnius is pulled in automatically)
requirements = python3==3.10.12,hostpython3==3.10.12,pygame

orientation = portrait
fullscreen = 0

# Android
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
# Required on CI, nobody is there to accept the license prompt
android.accept_sdk_license = True

# python-for-android: pinned to an older release that suits this pygame recipe
p4a.branch = v2024.01.21
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 0
