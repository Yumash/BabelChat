---
slug: min-tests-sveryaetsya-s-ci-a-ne-s-lokalnym-progonom
title: "MIN_TESTS сверяется с CI, а не с локальным прогоном; importorskip без объявленной зависимости — это молчаливо выключенный тест"
type: convention
tags: []
task: null
edges: []
---

Порог MIN_TESTS в .github/workflows/ci.yml нельзя снимать с локального прогона: CI ставит только requirements.txt, и всё, что стоит у разработчика «заодно», там отсутствует. Локально собиралось 821, в CI — 773, потому что PyYAML и cryptography не были объявлены, а pytest.importorskip превращал их отсутствие в пропуск. Итог: 27 тестов, проверяющих release.yml, не выполнялись ровно там, где этот workflow и работает, а порог был недостижим при любом зелёном прогоне — то есть красный CI перестал что-либо значить и оставался красным месяцами.
