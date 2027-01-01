[app]
title = My Pygame App
package.name = mypygamedemo
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ogg,mp3,ttf
version = 0.1

# Include python3 and pygame (or pygame-ce)
requirements = python3,pygame

# Orientation: landscape, portrait, or all
orientation = landscape
fullscreen = 1
android.accept_sdk_license = True

# Pin stable Android SDK & Build-Tools (fixes Aidl / 38.0.0rc2 error)
android.api = 33
android.minapi = 21
android.sdk = 33
android.build_tools = 33.0.2

# Android permissions (uncomment if needed)
# android.permissions = INTERNET,VIBRATE

[buildozer]
log_level = 2
warn_on_root = 1
