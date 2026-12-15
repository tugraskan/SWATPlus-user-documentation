---
description: "Type of demand object receiving manure: hru for application"
---

# ob\_typ

**Code reference:** `mallo(imro)%trn(i)%ob_typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_module.f90#L44), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L94)).

Character string (`len=10`, default `""`) identifying the receiving demand object type (`hru` for HRU application; source comments also mention `muni` and `divert`). In SWAT+ dev (`5d5a7a53`), only `"hru"` is crosswalked to decision tables and application methods in [`manure_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L98-L113), and `ob_typ` is echoed in demand output files ([`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_demand_output.f90#L23)).
