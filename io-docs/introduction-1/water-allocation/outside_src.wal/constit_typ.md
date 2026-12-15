---
description: "Source type for general constituent concentrations (`const`, `dtbl`, or `recall`)"
---

# constit_typ

**Code reference:** `osrc(isrc)%conc(lev)%constit_typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_module.f90#L135), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_osrc_read.f90#L49-L52)).

6-character source type for general constituent concentrations (`const`, `dtbl`, or `recall`) for the outside water source (default: `""`). Only `org_min_typ` and `org_min_name` are crosswalked and evaluated in `5d5a7a53`.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
