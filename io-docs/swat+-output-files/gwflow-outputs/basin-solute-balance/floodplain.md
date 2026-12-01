---
description: "Solute exchange between groundwater and floodplains"
---

# floodplain

**Code reference:** `sol_grid_fpln`, `sol_grid_fpln_mo(s)`, `sol_grid_fpln_yr(s)`, and `sol_grid_fpln_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1130-L1152); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1499); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1916); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2135-L2150)).

**Printed header value:** `floodplain` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L332); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Net floodplain-groundwater solute mass exchange summed over active interior cells (`stat == 1`) in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Positive values enter groundwater from floodplain water (when channel volume exceeds `10 m3`); negative values leave groundwater ([Floodplain solute](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_floodplain.f90#L138-L193)). In the outflow (`Q < 0`) branch, [`gwflow_floodplain`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_floodplain.f90#L141-L147) overwrites daily `gwsol_ss` with `=` and tests `solmass(s) > mass` on negative `solmass(s)`.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
