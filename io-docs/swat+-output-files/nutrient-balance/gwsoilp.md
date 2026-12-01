---
description: "Phosphorus transferred from the aquifer to the soil by the GWFlow module"
---

# gwsoilp

**Code reference:** `bnb_d%gwsoilp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L102)), `hnb_d(j)%gwsoilp` ([HRU assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L785)).

Labile phosphorus intended to represent groundwater-to-soil solute transfer when `gw_soil_flag == 1` and `gw_solute_flag == 1`. In `nut_solp`, SWAT+ adds `hru_soil(j, jj, 2)` to each layer's labile P pool and sums it into `gwsoilp(j)` before `hru_control` copies it to `hnb_d(j)%gwsoilp`. However, at `aa4179fe`, [`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L24) initializes `solmass(100) = 0.` and never assigns solute masses before calculating `layer_transfer` into `hru_soil` (`#L110-L115`), so `gwsoilp` is always `0.000` in HRU, LSU, and basin outputs. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L108), [GWFlow transfer loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L110-L115), [Labile P pool and diagnostic](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L50-L56).

**Unit:** kg P/ha for daily, monthly, and yearly rows; kg P/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
