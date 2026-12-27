---
slug: assume-deepl-sdk-1-x-global-retry-control-in-clean-builds
title: "Assume DeepL SDK 1.x global retry control in clean builds"
type: dead_end
tags: []
task: review-alpha5
edges: []
---

Approach: Assume DeepL SDK 1.x global retry control in clean builds
Reason: Clean venv uses 2.1.0 without Translator or http_client. Use DeepLClient(max_retries=0) for 2.x. Verification #375 invalidated by edits.
