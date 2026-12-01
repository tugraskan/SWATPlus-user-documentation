---
description: "Nitrogen moving from the fresh organic pool (residue) to the nitrate and active organic pools"
---

# rsd_nitorg_n

**Code reference:** `hnb_d(j)%rsd_nitorg_n` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L93-L94), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `rsd_nitorg_n` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L379)).

This is the 12th of the 19 values of the nutrient-balance record. In `cswat = 0`, `rsd_decomp` adds `0.8 * decomp%n` to `hnb_d(j)%rsd_nitorg_n`, and `nut_nminrl` immediately zeroes it before output; in `cswat = 2`, `cbn_rsd_transfer` zeroes this legacy diagnostic as well. The printed value is therefore always `0.000` in `aa4179fe`. [Surface-residue decomposition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rsd_decomp.f90#L118-L127), [Legacy clear](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L82-L88), [SWAT-C clear](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_rsd_transfer.f90#L58-L64).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
