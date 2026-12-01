---
description: "Nitrogen lost from the nitrate pool by denitrification"
---

# denit

**Code reference:** `hnb_d(j)%denit` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L89), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `denit` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L375)).

This is the 8th of the 19 values of the nutrient-balance record. Populated in both carbon modes (`nut_nminrl` for `cswat = 0`, skipping active septic layers; `cbn_zhang2` for `cswat = 2`), it sums daily nitrate lost by denitrification across soil layers whenever soil water factor `sut >= bsn_prm%sdnco`. [Static denitrification](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L195-L206), [SWAT-C denitrification](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L438-L444).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
