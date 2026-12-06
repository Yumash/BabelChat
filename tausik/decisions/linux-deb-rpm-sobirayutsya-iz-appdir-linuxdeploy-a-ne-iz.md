---
slug: linux-deb-rpm-sobirayutsya-iz-appdir-linuxdeploy-a-ne-iz
task: linux-release-packaging
date: "2026-07-25"
edges: []
---

## Decision

Linux .deb/.rpm собираются из AppDir linuxdeploy, а не из PyInstaller onedir напрямую.

## Rationale

Onedir — полубундл: collect_all тянет libgtk-4/libgdk_pixbuf/libtiff с хоста Ubuntu, а те линкуются на libjpeg.so.8 (Ubuntu soname), которого нет на Debian 13/Fedora. Пакет из onedir ставился и не запускался. AppDir от linuxdeploy уже сделан связным, поэтому пакетируется он. Следствие: жирные пакеты с минимумом зависимостей (только 4 библиотеки, которые linuxdeploy оставляет хосту) — для доставки через GitHub Releases это правильный размен против матрицы per-distro зависимостей.
