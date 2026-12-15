---
description: "Salt added to HRU soil layers by GWFlow groundwater–soil exchange, summed across HRUs and ions"
---

# gwup_kg

**Code reference:** `salt_basin(8)` ([calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/salt_balance.f90#L126-L133)).

Salt added to HRU soil layers by GWFlow groundwater–soil exchange, summed across HRUs and ions. On this revision, `gwup_kg` stays zero because the local `gw_soil_flag` guard is initialized to `0`, making the soil-transfer block unreachable. [Groundwater-to-soil transfer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/salt_lch.f90#L59-L89)

**Unit:** kg for daily, monthly, and yearly output. The average-annual value is kg/yr.

See [reporting periods](basin-salt-balance.md#reporting-periods) for aggregation.

[Back to schema](basin-salt-balance.md).
