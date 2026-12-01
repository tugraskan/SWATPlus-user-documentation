---
description: "Solute mass entering groundwater from channel seepage"
---

# sw_gw

**Code reference:** `sol_grid_swgw`, `sol_grid_swgw_mo(s)`, `sol_grid_swgw_yr(s)`, and `sol_grid_swgw_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1115-L1148); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1490); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1907); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2120-L2141)).

**Printed header value:** `sw_gw` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L329); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L464)).

Solute mass entering active cells (`stat == 1`) from channel leakage (`Q > 0`) when channel volume exceeds `10 m3`, recorded as a positive quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L180-L246) assigns daily `gwsol_ss(cell_id)%solute(s)%swgw` with `=` rather than `+`, so repeated channel connections on the same cell overwrite earlier daily values.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
