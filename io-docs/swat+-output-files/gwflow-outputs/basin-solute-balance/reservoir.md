---
description: "Solute exchange between groundwater and reservoirs"
---

# reservoir

**Code reference:** `sol_grid_resv`, `sol_grid_resv_mo(s)`, `sol_grid_resv_yr(s)`, and `sol_grid_resv_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1127-L1151); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1497); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1914); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2132-L2148)).

**Printed header value:** `reservoir` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L331); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Net reservoir-groundwater solute mass exchange summed over active interior cells (`stat == 1`) in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Positive values enter groundwater when reservoir volume exceeds `10 m3`; negative values leave groundwater ([Reservoir solute](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_reservoir.f90#L103-L165)). In the outflow (`Q < 0`) branch, [`gwflow_reservoir`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_reservoir.f90#L107-L114) overwrites `gwsol_ss` with `=` and tests `solmass(s) > mass` on negative `solmass(s)`.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
