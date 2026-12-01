---
description: "Solute mass transferred from groundwater to soil (always 0 in aa4179fe)"
---

# soil

**Code reference:** `sol_grid_soil`, `sol_grid_soil_mo(s)`, `sol_grid_soil_yr(s)`, and `sol_grid_soil_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1126-L1149); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1492); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1909); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2131-L2143)).

**Printed header value:** `soil` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L329); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L465)).

In SWAT+ `dev` (`aa4179fe`), this column is always `0` across all reporting periods (`_day`, `_mon`, `_yr`, `_aa`). Although `gwflow_soil` distributes water to HRU soil layers, local `solmass` stays `0` and `gwsol_ss(:)%solute(:)%soil` has no writer ([`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L24); [soil solute loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_soil.f90#L110-L115)).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
