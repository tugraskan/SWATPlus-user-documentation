---
description: "Incoming carbonaceous biochemical oxygen demand"
---

# cbod

**Code reference:** `ob(icmd)%hin_d(iin)%cbod` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L20); [declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L43)).

Incoming carbonaceous biochemical oxygen demand.

**Unit:** kg.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1339-L1491) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. Note that for full HRUs, [`hru_hyds.f90#L76-L81`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_hyds.f90#L76-L81) multiplies `cbodu` (`mg/L`) by `1 / (1000 * flo)` rather than `flo / 1000`, so HRU-derived `cbod` values are scaled down by `10^6 * flo^2` relative to mass in `kg`. Important: the [yearly CSV write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydin_output.f90#L56) inserts an extra receiving-object number after `type`, giving 29 values under 28 headings. Use the matching TXT or repair the CSV layout before interpreting later columns.

[Back to the output table](README.md).
