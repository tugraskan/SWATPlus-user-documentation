---
description: "Solute mass entering groundwater from recharge ponds"
---

# pond

**Code reference:** `sol_grid_pond`, `sol_grid_pond_mo(s)`, `sol_grid_pond_yr(s)`, and `sol_grid_pond_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1119); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `pond` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L243); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L336)).

Solute mass entering active interior cells (`stat == 1`) from recharge-pond seepage in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_pond`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pond.f90#L265-L320) assigns daily `gw_sol_ss(cell_id)%solute(s)%pond = rech_mass_cell(s)` with `=`, so if multiple ponds recharge the same cell on one day, the daily slot stores only the last pond's contribution.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
