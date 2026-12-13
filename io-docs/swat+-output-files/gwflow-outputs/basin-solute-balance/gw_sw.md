---
description: "Solute mass discharged from groundwater to channels"
---

# gw_sw

**Code reference:** `sol_grid_gwsw`, `sol_grid_gwsw_mo(s)`, `sol_grid_gwsw_yr(s)`, and `sol_grid_gwsw_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1080-L1115); [monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `gw_sw` ([daily header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L239); [AA header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L333)).

Solute mass leaving active cells (`stat == 1`) with groundwater discharge to channels (`Q < 0`), recorded as a negative quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Note that [`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L149-L158) overwrites daily `gw_sol_ss(cell_id)%solute(s)%gwsw` with `=` rather than `+` when multiple connections share a cell, and tests `solmass(s) > mass` on negative `solmass(s)` so the mass-cap check does not trigger.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
