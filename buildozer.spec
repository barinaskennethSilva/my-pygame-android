
[app]

title = My Python Application

package.name = mypythonapp

package.domain = org.example

source.dir = .

source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf

version = 1.0

requirements = python3,kivy

orientation = portrait

fullscreen = 0


[buildozer]

log_level = 2

warn_on_root = 1


[app]

android.permissions = INTERNET

android.api = 33

android.minapi = 23

android.archs = arm64-v8a

android.accept_sdk_license = True
