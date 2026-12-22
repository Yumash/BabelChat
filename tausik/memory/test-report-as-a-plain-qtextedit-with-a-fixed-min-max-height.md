---
slug: test-report-as-a-plain-qtextedit-with-a-fixed-min-max-height
title: "Test report as a plain QTextEdit with a fixed min/max height"
type: dead_end
tags: []
task: ui-safe-fixes-before-run
edges: []
---

Approach: Test report as a plain QTextEdit with a fixed min/max height
Reason: It stood 170 px tall while empty and pushed the memory option below the fold; replaced by _ReportBox, hidden until a report and sized to its text
