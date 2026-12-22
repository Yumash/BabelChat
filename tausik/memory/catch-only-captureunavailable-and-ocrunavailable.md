---
slug: catch-only-captureunavailable-and-ocrunavailable
title: "catch only CaptureUnavailable and OcrUnavailable"
type: dead_end
tags: []
task: ocr-reader-survives-foreign-errors
edges: []
---

Approach: catch only CaptureUnavailable and OcrUnavailable
Reason: a GLib.Error or a model-load error ended the thread for good; every exception is now caught and retried
