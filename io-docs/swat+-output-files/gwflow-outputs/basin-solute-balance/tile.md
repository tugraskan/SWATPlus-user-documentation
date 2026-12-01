---
description: "Solute mass discharged through tile drains"
---

# tile

**Code reference:** `sol_grid_tile`, `sol_grid_tile_mo(s)`, `sol_grid_tile_yr(s)`, and `sol_grid_tile_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1125-L1151); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1497); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1914); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2130-L2148)).

**Printed header value:** `tile` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L331); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Solute mass leaving active interior cells (`stat == 1`) with groundwater tile-drain discharge, recorded as a negative quantity in `kg` ([Tile solute](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_tile.f90#L85-L95)). Daily `gwsol_ss(cell_id)%solute(s)%tile` is assigned with `=`, replacing earlier qualifying calls on the same cell in a day. Monthly and yearly rows report period totals (`kg`); `_aa` divides by `real(time%nbyr)` (`kg/yr`).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
