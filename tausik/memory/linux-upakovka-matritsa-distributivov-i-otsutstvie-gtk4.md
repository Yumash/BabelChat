---
slug: linux-upakovka-matritsa-distributivov-i-otsutstvie-gtk4
title: "Linux-упаковка: матрица дистрибутивов и отсутствие gtk4-layer-shell в Ubuntu 24.04"
type: context
tags:
  - appimage
  - deb
  - gtk4
  - linux
  - packaging
  - rpm
task: linux-release-packaging
edges: []
---

Замерено в контейнерах 24.07.2026:
| дистрибутив | glibc | GTK4 | gtk4-layer-shell |
|---|---|---|---|
| Ubuntu 24.04 (хост сборки GH Actions) | 2.39 | 4.14.5 | ОТСУТСТВУЕТ в репозиториях |
| Debian 13 | 2.41 | 4.18.6 | libgtk4-layer-shell0 1.0.4 |
| Fedora 41 | 2.40 | 4.16.13 | gtk4-layer-shell 1.0.3 |

Следствия для сборки:
1. Собирать на ubuntu-24.04 — у него самый низкий glibc (2.39), бинарники пойдут и на Debian 13, и на Fedora 41. Обратное неверно.
2. gtk4-layer-shell для AppImage надо собирать из исходников (meson), иначе build-linux.fish молча пропустит его (там `if test -f $cand`) и Wayland-оверлей отвалится в X11-fallback. Именно ради этой библиотеки в скрипте написан LD_PRELOAD-хук в apprun_hooks/.
3. Для .deb зависимость на libgtk4-layer-shell0 не может быть жёсткой: на Debian 13 пакет есть, на Ubuntu 24.04 нет. Только Recommends. Для .rpm на Fedora можно жёстко.
4. Опасение про переход girepository-1.0 → 2.0 на Fedora не подтвердилось: F41 несёт gobject-introspection 1.82, который предоставляет libgirepository-1.0.so.1.

Связано с [[konvenciya-ci-hrapovik-po-chislu-testov]].
