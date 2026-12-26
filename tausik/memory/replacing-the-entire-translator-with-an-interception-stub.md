---
slug: replacing-the-entire-translator-with-an-interception-stub
title: "Replacing the entire translator with an interception stub"
type: dead_end
tags: []
task: alpha5-replay-stop
edges: []
---

Approach: Replacing the entire translator with an interception stub
Reason: After cancellation was added to the service, pipeline.stop needs its lifecycle too. Intercept only the request method.
