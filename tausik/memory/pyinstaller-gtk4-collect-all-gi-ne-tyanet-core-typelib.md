---
slug: pyinstaller-gtk4-collect-all-gi-ne-tyanet-core-typelib
title: "PyInstaller + GTK4: collect_all(\"gi\") не тянет core-typelib, layer-shell грузится по имени .so.0"
type: gotcha
tags:
  - appimage
  - gtk4
  - linux
  - packaging
  - pyinstaller
  - typelib
task: linux-release-packaging
edges: []
---

Два бага Linux-сборки, оба видны только на системе БЕЗ gir1.2-gtk-4.0 (dev-бокс их скрывает):
1. collect_all("gi") в build-linux.spec собирает GLib/GObject/Gio/Pango/GdkPixbuf/cairo, но НЕ ядро GTK4 — Gtk-4.0, Gdk-4.0, Graphene-1.0, Gsk-4.0. Их .so бандлятся, typelib — нет. PyInstaller gi-хук знает GTK3, GTK4 не резолвит. Симптом: «ValueError: Namespace Gtk not available» (overlay_gtk.py). Фикс: цикл сбора этих 4 typelib в gi_typelibs (как для Gtk4LayerShell).
2. overlay_gtk._load_layer_shell() грузит libgtk4-layer-shell через ctypes.CDLL по именам «.so» и «.so.0» под sys._MEIPASS, а спек бандлил реальный файл .so.1.0.4 → не находило. Фикс: shutil.copy2(realpath, tmp/libgtk4-layer-shell.so.0), бандлить под .so.0.
3. Даже с (2) AppImage падал: deps layer-shell (libwayland-egl в usr/lib, libgtk-4 в _internal) вне пути загрузчика. Preload-хук контрибьютора лежал в apprun_hooks/ (подчёркивание), но сгенерированный linuxdeploy AppRun источит РОВНО ОДИН файл из apprun-hooks/ (дефис) — linuxdeploy-plugin-gtk.sh. Хук не выполнялся. Фикс в build-linux.fish: дописать LD_LIBRARY_PATH=usr/lib:_internal в конец GTK-плагина, который допишет это в реально источимый хук.

Проверять Linux-пакеты ТОЛЬКО установкой в чистом контейнере (debian:13/ubuntu:24.04/fedora:41), не фактом сборки — все три бага прошли бы зелёную сборку. Payload для deb/rpm брать из AppDir linuxdeploy, НЕ из PyInstaller onedir: onedir полубундл, тянет libjpeg.so.8 (Ubuntu soname) и не ставится на Debian. См. [[linux-upakovka-matrica-distributivov]].
