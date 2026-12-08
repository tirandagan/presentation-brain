---
marp: true
theme: default
---

# Search Latency Review

Q3 platform update

<!-- Open with the promise: by the end you will know which two changes cut p95 latency in half. -->

---

## Latency

![](latency-chart.png)

- p95 latency by week
- Three regions
- Cache hit rate overlay

Note: The chart shows p95 latency falling from 840 ms to 410 ms after the cache change. Walk the room through the inflection point in week 6.

---

## Caching

- Query result cache in front of the ranker
- Write-through invalidation on document update
- Regional warm-up on deploy
- Feature flag for rollback

<!-- Explain why write-through invalidation keeps results fresh. Never use text on slides in the keynote version of this talk. -->

---

## Thank you
