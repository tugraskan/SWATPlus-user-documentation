---
description: "Plant nitrogen uptake"
---

# nuptake

**Code reference:** `hnb_d(j)%nuptake` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L99), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `nuptake` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L383)).

This is the 16th of the 19 values of the nutrient-balance record. `pl_nup` adds soil nitrate uptake and `fixn` into the HRU accumulator `nplnt(j)` and assigns `hnb_d(j)%nuptake = hnb_d(j)%nuptake + nplnt(j)`. Because `pl_nup` zeroes `hnb_d(j)%nuptake = 0.` on every plant call and returns early if demand `uno3d(ipl) < 1.e-6`, a later plant call in a multi-plant HRU with negligible demand resets the output to `0.000`, whereas a later active call assigns the cumulative HRU `nplnt(j)`. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L59), [Uptake and fixation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_nup.f90#L64-L100).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
