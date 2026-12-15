---
description: "Solute exchange between groundwater and canals"
---

# canal

**Code reference:** `sol_grid_canl`, `sol_grid_canl_mo(s)`, `sol_grid_canl_yr(s)`, and `sol_grid_canl_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1119); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `canal` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L242); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L336)).

Net canal-groundwater solute mass exchange across active interior cells (`stat == 1`) in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Only `gwflow_canal_div` and `gwflow_canal_ext` run in SWAT+ dev (`5d5a7a53`) because `gw_chan_canl_info(:)%ncanal` remains `0` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1294-L1310); [Diversion canal solute](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_canal_div.f90#L136-L185); [External canal solute](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_canal_ext.f90#L102-L136)). For outflow (`Q < 0`), SWAT+ dev caps the negative `solmass(s)` at the mass stored in the cell (`-solmass(s) > mass`); before dev commit 14bb35b (including `aa4179fe`), the test `solmass(s) > mass` could not trigger on a negative value.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
