---
slug: ci-hrapovik-po-chislu-testov-porog-junit-atribut-tests-ne
title: "CI-храповик по числу тестов: порог = junit-атрибут tests, не строка «collected»"
type: convention
tags:
  - ci
  - github-actions
  - ratchet
  - tests
task: ci-test-count-floor
edges: []
---

В .github/workflows/ci.yml шаг Guard test count держит порог MIN_TESTS. Правила: поднимать порог свободно, понижать — только осознанно и в том же коммите, что удаляет тесты. Ловушка при обновлении числа: гард читает атрибут `tests` из junit-XML, который считает passed + skipped, и это на единицу больше, чем консольная строка pytest «collected N items / 1 skipped». Сейчас 169 = 168 passed + 1 skipped (tests/test_tray_sni.py уходит в skip на импорте через pytest.importorskip("gi"), так как на windows-latest нет PyGObject). Брать число надо из отчёта, а не из консоли и не с машины разработчика. Сообщения гарда держим в ASCII: stderr на windows-latest бывает cp1252, em-dash печатается как мусор. Причина существования гарда — [[gotcha-o-poterie-testov-cherez-zip]]: 14.07.2026 коммит d9f8f9f снёс 124 теста, CI оставался зелёным 10 дней.
