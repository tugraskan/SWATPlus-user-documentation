---
description: "Phosphorus moving from the fresh organic pool (residue) to the labile and organic pools"
---

# rsd_laborg_p

**Code reference:** `hnb_d(j)%rsd_laborg_p` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L95-L96), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `rsd_laborg_p` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L380)).

This is the 13th of the 19 values of the nutrient-balance record. In `cswat = 0`, `rsd_decomp` adds `0.8 * decomp%p` to `hnb_d(j)%rsd_laborg_p`, and `nut_nminrl` immediately zeroes it before output; in `cswat = 2`, `cbn_rsd_transfer` zeroes this legacy diagnostic as well. The printed value is therefore always `0.000` in `aa4179fe`. [Surface-residue decomposition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/rsd_decomp.f90#L118-L127), [Legacy clear](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L82-L88), [SWAT-C clear](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_rsd_transfer.f90#L58-L64).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg P/ha (`_day`, `_mon`, `_yr`); kg P/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
