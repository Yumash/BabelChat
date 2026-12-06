---
slug: ci-actions-node24-bump
title: "Убрать депрекейшн Node 20: поднять версии GitHub Actions"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: trivial
call_budget: 7
defect_of: null
scope: ".github/workflows/ci.yml, .github/workflows/release.yml — только версии в uses:. Ветка ci-actions-bump от main, MR."
scope_exclude: "Логика workflow, шаги, код продукта. Закомментированный curseforge-блок."
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-25T07:05:44Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 0
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Устранить единственное предупреждение CI — «Node.js 20 is deprecated» — подняв все GitHub Actions в ci.yml и release.yml до минимального мажора на node24. Инпуты не меняются, только версии.

## Acceptance Criteria

1. checkout@v4→v5, setup-python@v5→v6, upload-artifact@v4→v6, download-artifact@v4→v7, action-gh-release@v2→v3 в ci.yml и release.yml (активные шаги).
2. Каждая версия на node24 (проверено по action.yml runs.using).
3. CI на main после пуша зелёный.
ОШИБКА/ГРАНИЦА (негативный кейс): если после пуша annotations нового CI-прогона ВСЁ ЕЩЁ содержат «Node.js 20 is deprecated» — значит какой-то uses: остался на node20-мажоре, и задача ПРОВАЛЕНА. Граница: download-artifact v5 и v6 ещё на node20 — взять v5/v6 будет ошибкой, нужен v7.

## Plan

## Rollback

git revert / git checkout main -- .github/workflows/. Изменение чисто версионное, обратимо.

## Journal

- 2026-07-25T07:05:37Z [implementation] — AC verified: (1) checkout v5, setup-python v6, upload-artifact v6, download-artifact v7, action-gh-release v3 в обоих workflow. (2) все на node24 по action.yml runs.using. (3) CI на main success. НЕГАТИВ: annotations нового прогона на main содержат 0 строк 'Node.js 20' (было — ровно эта строка). Граница соблюдена: download-artifact взят v7, т.к. v5/v6 ещё node20. Закомментированный curseforge-блок не тронут.
