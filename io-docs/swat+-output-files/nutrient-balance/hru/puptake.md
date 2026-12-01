---
description: "Plant phosphorus uptake"
---

# puptake

**Code reference:** `hnb_d(j)%puptake` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L100), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `puptake` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L384)).

This is the 17th of the 19 values of the nutrient-balance record. `pl_pup` adds root-zone labile P uptake into `pplnt(j)` and assigns `hnb_d(j)%puptake = hnb_d(j)%puptake + pplnt(j)`. Because `pl_pup` zeroes `hnb_d(j)%puptake = 0.` on every plant call and returns early if demand `uapd(ipl) < 1.e-6`, a later plant call in a multi-plant HRU with negligible demand resets the output to `0.000`, whereas a later active call assigns the cumulative HRU `pplnt(j)`. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L61), [Plant uptake](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_pup.f90#L53-L81).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg P/ha (`_day`, `_mon`, `_yr`); kg P/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
