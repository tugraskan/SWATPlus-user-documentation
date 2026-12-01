---
description: "Solute mass removed by saturation-excess discharge"
---

# sat_excess

**Code reference:** `sol_grid_satx`, `sol_grid_satx_mo(s)`, `sol_grid_satx_yr(s)`, and `sol_grid_satx_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1116-L1149); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1491); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1908); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2121-L2142)).

**Printed header value:** `sat_excess` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L329); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L465)).

Solute mass removed from active cells (`stat == 1`) with saturation-excess discharge, recorded as a negative quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_satexcess`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_satexcess.f90#L92-L103) assigns the daily slot with `=`, replacing earlier events on the same cell within a day.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
