---
description: "Solute exchange between groundwater and floodplains"
---

# floodplain

**Code reference:** `sol_grid_fpln`, `sol_grid_fpln_mo(s)`, `sol_grid_fpln_yr(s)`, and `sol_grid_fpln_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1119); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `floodplain` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L243); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L336)).

Net floodplain-groundwater solute mass exchange summed over active interior cells (`stat == 1`) in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Positive values enter groundwater from floodplain water (when the channel's inflow volume for the day exceeds `10 m3`); negative values leave groundwater ([Floodplain solute](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L136-L191)). In the outflow (`Q < 0`) branch, [`gwflow_floodplain`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L139-L147) overwrites daily `gw_sol_ss` with `=` and tests `solmass(s) > mass` on negative `solmass(s)`.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
