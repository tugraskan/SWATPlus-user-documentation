---
description: "Nitrogen moving from the active organic pool to the stable pool"
---

# act_sta_n

**Code reference:** `hnb_d(j)%act_sta_n` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L91), [writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L73)).

**Printed header value:** `act_sta_n` ([header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L377)).

This is the 10th of the 19 values of the nutrient-balance record. When `cswat = 0`, `nut_nminrl` records the signed flux between active and stable organic N (positive active-to-stable, negative stable-to-active). When `cswat = 2` (SWAT-C), `cbn_rsd_transfer` resets this legacy diagnostic to `0.` and CENTURY/SWAT-C pool calculations leave it at zero. [Static soil transfer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/nut_nminrl.f90#L115-L125), [SWAT-C reset](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cbn_rsd_transfer.f90#L60-L66).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
