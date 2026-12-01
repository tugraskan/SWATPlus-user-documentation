---
description: "Solute mass discharged from groundwater to channels"
---

# gw_sw

**Code reference:** `sol_grid_gwsw`, `sol_grid_gwsw_mo(s)`, `sol_grid_gwsw_yr(s)`, and `sol_grid_gwsw_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1114-L1148); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1490); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1907); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2119-L2141)).

**Printed header value:** `gw_sw` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L328); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L464)).

Solute mass leaving active cells (`stat == 1`) with groundwater discharge to channels (`Q < 0`), recorded as a negative quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Note that [`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L152-L161) overwrites daily `gwsol_ss(cell_id)%solute(s)%gwsw` with `=` rather than `+` when multiple connections share a cell, and tests `solmass(s) > mass` on negative `solmass(s)` so the mass-cap check does not trigger.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
