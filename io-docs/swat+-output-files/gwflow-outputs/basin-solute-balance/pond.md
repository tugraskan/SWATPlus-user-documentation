---
description: "Solute mass entering groundwater from recharge ponds"
---

# pond

**Code reference:** `sol_grid_pond`, `sol_grid_pond_mo(s)`, `sol_grid_pond_yr(s)`, and `sol_grid_pond_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1131-L1152); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1500); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1917); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2136-L2151)).

**Printed header value:** `pond` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L332); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Solute mass entering active interior cells (`stat == 1`) from recharge-pond seepage in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_pond`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_pond.f90#L265-L320) assigns daily `gwsol_ss(cell_id)%solute(s)%pond = rech_mass_cell(s)` with `=`, so if multiple ponds recharge the same cell on one day, the daily slot stores only the last pond's contribution.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
