---
description: "Outgoing ammonia nitrogen"
---

# nh3

**Code reference:** `ht1%nh3` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydout_output.f90#L22); [declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L41)).

Outgoing ammonia nitrogen.

**Unit:** kg N.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1339-L1491) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. Full HRUs ([`hru_hyds.f90#L74`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_hyds.f90#L74)) and HRU-LTEs ([`hru_lte_control.f90#L437`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L437)) output `0` for `nh3`, whereas channels, reservoirs, wetlands, `recall`, and `exco` objects can carry non-zero ammonia loads.

[Back to the output table](README.md).
