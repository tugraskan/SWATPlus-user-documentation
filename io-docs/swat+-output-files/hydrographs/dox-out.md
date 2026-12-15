---
description: "Outgoing dissolved oxygen"
---

# dox

**Code reference:** `ht1%dox` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydout_output.f90#L22); [declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L44)).

Outgoing dissolved oxygen.

**Unit:** kg.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1339-L1491) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. Note that for full HRUs, [`hru_hyds.f90#L76-L82`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_hyds.f90#L76-L82) multiplies `doxq` (`mg/L`) by `1 / (1000 * flo)` rather than `flo / 1000`, so HRU-derived `dox` values are scaled down by `10^6 * flo^2` relative to mass in `kg`.

[Back to the output table](README.md).
