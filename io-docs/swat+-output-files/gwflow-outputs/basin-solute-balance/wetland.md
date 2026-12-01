---
description: "Solute mass leaving groundwater for wetlands"
---

# wetland

**Code reference:** `sol_grid_wetl`, `sol_grid_wetl_mo(s)`, `sol_grid_wetl_yr(s)`, and `sol_grid_wetl_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1128-L1152); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1498); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1915); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2133-L2149)).

**Printed header value:** `wetland` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L331); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Solute mass leaving active interior cells (`stat == 1`) with groundwater discharge to wetlands, recorded as a negative quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_wetland`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_wetland.f90#L104-L125) populates `gwsol_ss` for all solutes (`s = 1..gw_nsolute`, using `=` assignment per cell) even though only NO3 and P are transferred to `wet(hru_id)` (salt and conservative-constituent blocks are left as comments).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
