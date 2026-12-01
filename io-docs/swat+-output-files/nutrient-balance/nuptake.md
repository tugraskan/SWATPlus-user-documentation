---
description: "Plant nitrogen uptake"
---

# nuptake

**Code reference:** `bnb_d%nuptake` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L99)).

The uptake routine (`pl_nup`) adds symbiotic N fixation (`fixn`) to the HRU soil nitrate uptake accumulator `nplnt(j)` before assigning `hnb_d(j)%nuptake = hnb_d(j)%nuptake + nplnt(j)`. However, `pl_nup` zeroes `hnb_d(j)%nuptake = 0.` at entry on every plant call, and returns early when that plant's N demand `uno3d(ipl) < 1.e-6`. In multi-plant HRUs, a later plant with negligible demand therefore resets the diagnostic to `0.000` even after an earlier plant took up nitrogen, whereas a later plant with demand above `1.e-6` overwrites it with the cumulative HRU `nplnt(j)`. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L59), [Uptake and fixation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nup.f90#L64-L100).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
