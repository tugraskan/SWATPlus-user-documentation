---
description: "Aquifer carbon percentage under a mismatched nitrogen heading"
---

# orgn

**Code reference:** `aqu_d(iaq)%cbn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L46); [mismatched header/unit](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L122); [initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L178)).

The printed `orgn` position writes `aqu_d%cbn`, initialized from the aquifer's organic-carbon percentage (`aqu_dat%cbn`, default `0.5`). It does not contain organic nitrogen, and `aqu_1d_control` never modifies it during simulation, so it stays static at its initialized value.

**Unit:** percent (`%`), from the carbon declaration and initialization. The printed `kg/ha_N` unit ([units definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L150)) is wrong for this field.

The `cbn_init` calibration entry updates `aqu_dat%cbn` after `aqu_d%cbn` has already been copied, so the printed column retains the pre-calibration value ([calibration behavior](README.md#calibration-and-reported-values)).

The `+`, `/`, and `*` operators copy `cbn` without summing, dividing, or scaling by area, and `aqu_add` assigns the right operand (`aqo3%cbn = aqo2%cbn`) ([operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L175-L242)). Consequently, individual monthly, yearly, and average-annual outputs keep the static value, and basin output reports the last aquifer's `cbn` value rather than an area-weighted mean—even if that aquifer has zero area weight.

[Back to the output table](README.md).
