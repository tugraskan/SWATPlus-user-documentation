---
description: "Solute mass discharged through tile drains"
---

# tile

**Code reference:** `sol_grid_tile`, `sol_grid_tile_mo(s)`, `sol_grid_tile_yr(s)`, and `sol_grid_tile_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1118); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `tile` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L242); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L336)).

Solute mass leaving active interior cells (`stat == 1`) with groundwater tile-drain discharge, recorded as a negative quantity in `kg` ([Tile solute](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_tile.f90#L85-L95)). Daily `gw_sol_ss(cell_id)%solute(s)%tile` is assigned with `=`, replacing earlier qualifying calls on the same cell in a day. Monthly and yearly rows report period totals (`kg`); `_aa` divides by `real(time%nbyr)` (`kg/yr`).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
