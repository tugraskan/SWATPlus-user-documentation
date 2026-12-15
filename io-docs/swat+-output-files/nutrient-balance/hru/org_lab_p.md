---
description: "Phosphorus moving from the organic pool to the labile pool"
---

# org_lab_p

**Code reference:** `hnb_d(j)%org_lab_p` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L92), [writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L73)).

**Printed header value:** `org_lab_p` ([header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L378)).

This is the 11th of the 19 values of the nutrient-balance record. When `cswat = 0`, `nut_nminrl` records phosphorus mineralized from the stable humus organic P pool (`hsta(k)%p`) into labile P. When `cswat = 2` (SWAT-C), `cbn_rsd_transfer` resets this legacy diagnostic to `0.` and CENTURY/SWAT-C transformations leave it at zero. [Static humus P transfer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/nut_nminrl.f90#L129-L145), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cbn_rsd_transfer.f90#L60-L66).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg P/ha (`_day`, `_mon`, `_yr`); kg P/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
