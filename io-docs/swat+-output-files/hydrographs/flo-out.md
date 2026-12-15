---
description: "Outgoing water volume"
---

# flo

**Code reference:** `ht1%flo` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydout_output.f90#L22); [declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L34)).

Outgoing water volume.

**Unit:** m3.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1339) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. The writers perform no volume-to-rate conversion. The printed units row says `m^3/s`, whereas the source declares this component as volume and the writer makes no division by 86400; interpret the numeric value with the upstream hydrograph's volume convention.

[Back to the output table](README.md).
