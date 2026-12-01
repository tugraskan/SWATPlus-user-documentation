---
description: "Plant phosphorus uptake"
---

# puptake

**Code reference:** `bnb_d%puptake` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L100)).

Phosphorus added to plant biomass from labile P in the root zone (`pplnt(j)`). Because `pl_pup` zeroes `hnb_d(j)%puptake = 0.` at entry on every plant call and returns early when that plant's P demand `uapd(ipl) < 1.e-6`, a later plant call in a multi-plant HRU with negligible demand resets the printed diagnostic to `0.000` even after an earlier plant took up phosphorus, whereas a later active call assigns the cumulative HRU `pplnt(j)`. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L61), [Plant uptake](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_pup.f90#L53-L81).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
