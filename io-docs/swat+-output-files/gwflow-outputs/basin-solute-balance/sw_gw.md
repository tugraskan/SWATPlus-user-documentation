---
description: "Solute mass entering groundwater from channel seepage"
---

# sw_gw

**Code reference:** `sol_grid_swgw`, `sol_grid_swgw_mo(s)`, `sol_grid_swgw_yr(s)`, and `sol_grid_swgw_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1080-L1115); [monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `sw_gw` ([daily header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L240); [AA header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L333)).

Solute mass entering active cells (`stat == 1`) from channel leakage (`Q > 0`) when the channel's inflow volume for the day (`ht1%flo`, before this exchange) exceeds `10 m3`, recorded as a positive quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L177-L243) assigns daily `gw_sol_ss(cell_id)%solute(s)%swgw` with `=` rather than `+`, so repeated channel connections on the same cell overwrite earlier daily values.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
