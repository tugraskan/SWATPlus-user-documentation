---
description: "Nitrate added to the soil from the aquifer"
---

# gwsoiln

**Code reference:** `hnb_d(j)%gwsoiln` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L101), [HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L784), [writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

**Printed header value:** `gwsoiln` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L385)).

This is the 18th of the 19 values of the nutrient-balance record. In `nut_nlch`, SWAT+ sums `hru_soil(j, jj, 1)` into `gwsoiln(j)` when `gw_soil_flag == 1` and `gw_solute_flag == 1`, and `hru_control` copies `gwsoiln(j)` to `hnb_d(j)%gwsoiln`. However, at `aa4179fe`, [`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L24) initializes `solmass(100) = 0.` and never populates it before computing `layer_transfer` into `hru_soil` (`#L110-L115`), so `gwsoiln` is always `0.000`. [GWFlow transfer loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L110-L115), [Nitrate pool and diagnostic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nlch.f90#L60-L66).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
