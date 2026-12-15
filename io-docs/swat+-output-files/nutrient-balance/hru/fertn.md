---
description: "Total nitrogen applied to soil"
---

# fertn

**Code reference:** `hnb_d(j)%fertn` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L86), [HRU assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L781), [writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L73)).

**Printed header value:** `fertn` ([header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L372)).

This is the 5th of the 19 values of the nutrient-balance record. It accumulates mineral and organic N applied during the day from commercial fertilizer (`pl_fert`), manure applications including grazing manure (`pl_manure` via `manu` or `pl_graze`), and direct wetland fertilization (`pl_fert_wet`). Grazing manure N is therefore counted in both `grzn` and `fertn`. [Daily reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/varinit.f90#L96), [Fertilizer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_fert.f90#L146), [Manure](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_manure.f90#L181), [Wetland](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_fert_wet.f90#L76).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
