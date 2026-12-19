[app]

title = ARENA PANEL V2 PREMIUM
package.name = arenapanelv2
package.domain = org.arena

source.dir = .
source.include_exts = py,json,png,jpg,kv,atlas

version = 2.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True

[buildozer]

log_level = 2
warn_on_root = 1
