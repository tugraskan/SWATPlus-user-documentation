---
description: "Phosphorus added to the soil from the aquifer"
---

# gwsoilp

**Code reference:** `hnb_d(j)%gwsoilp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L102), [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L785), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `gwsoilp` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L386)).

This is the 19th of the 19 values of the nutrient-balance record. In `nut_solp`, SWAT+ sums `hru_soil(j, jj, 2)` into `gwsoilp(j)` when `gw_soil_flag == 1` and `gw_solute_flag == 1`, and `hru_control` copies `gwsoilp(j)` to `hnb_d(j)%gwsoilp`. However, at `aa4179fe`, [`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L24) initializes `solmass(100) = 0.` and never populates it before computing `layer_transfer` into `hru_soil` (`#L110-L115`), so `gwsoilp` is always `0.000`. [GWFlow transfer loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L110-L115), [Labile P pool and diagnostic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L50-L56).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg P/ha (`_day`, `_mon`, `_yr`); kg P/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
