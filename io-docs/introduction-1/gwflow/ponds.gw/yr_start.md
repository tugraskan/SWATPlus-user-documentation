---
description: "First year of operation"
---

# yr_start

**Code reference:** `yr_start` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L134), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2083)).

Calendar year in which the pond starts operating. The pond starts operating on simulation day ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2085-L2095)):

$$n = (y - y_{0}) \times 365 + \sum_{k < m} D_{k} + d$$

where $y_{0}$ is the first simulation year and $D_{k}$ the days in each month before the start month, with February always 28 days. A start year before $y_{0}$ gives day 1. The simulation-day counter starts at 1 only when `pumpex.gw` is read; otherwise it starts at 0, so day numbers are one behind ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L997), [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L658)). This is listed in `MODEL_ISSUES.md`.
