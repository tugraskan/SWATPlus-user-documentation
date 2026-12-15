---
description: "Nitrogen moving from active organic pool to nitrate pool"
---

# act_nit_n

**Code reference:** `bnb_d%act_nit_n` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L90)).

In `cswat = 0`, `nut_nminrl` records mineralization from active organic nitrogen to soil nitrate. When `cswat = 2` (SWAT-C), `cbn_rsd_transfer` resets this legacy diagnostic to `0.` and the CENTURY/SWAT-C pool transformations leave it at zero. [Static transfer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/nut_nminrl.f90#L128-L145), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cbn_rsd_transfer.f90#L60-L66).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
