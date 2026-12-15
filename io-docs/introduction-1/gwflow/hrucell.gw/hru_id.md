---
description: "HRU number"
---

# hru_id

**Code reference:** `hru_id` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L149), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2292)).

HRU number. In the counting pass, numbers outside 1 to the number of HRUs are skipped ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2265-L2272)). In the reading pass, lines are taken in order for HRU 1, 2, … ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2286-L2292)), so a skipped number, or an HRU whose lines are not together, shifts the following lines to the wrong HRU. Keep the lines sorted by HRU.
