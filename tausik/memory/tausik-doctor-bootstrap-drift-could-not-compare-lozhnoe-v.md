---
slug: tausik-doctor-bootstrap-drift-could-not-compare-lozhnoe-v
title: "tausik doctor: \"Bootstrap drift — could not compare\" ложное в раскладке с .tausik-lib"
type: gotcha
tags:
  - doctor
  - false-positive
  - tausik
  - v1.7.0
task: tausik-upgrade-1-7-0
edges: []
---

`check_scripts_drift()` (.tausik-lib/scripts/service_doctor_drift.py:143) ищет исходник скриптов в `<project_dir>/scripts`, а в нашей раскладке источник лежит в `.tausik-lib/scripts`. src не находится → функция возвращает None → doctor печатает WARN "could not compare scripts/ vs .claude/scripts/". Это не дрейф — проверено побайтовым diff (с нормализацией CRLF) .claude/scripts/*.py и .claude/mcp/project/*.py против .tausik-lib: все SAME. Реальный дрейф проверять вручную diff-ом, либо смотреть tausik_self_check (drift_detected). Актуально для Tausik v1.7.0.
