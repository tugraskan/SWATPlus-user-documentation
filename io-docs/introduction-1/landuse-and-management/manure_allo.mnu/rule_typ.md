---
description: "Allocation rule type for the manure allocation object (read but not used in dev 5d5a7a53)"
---

# rule\_typ

**Code reference:** `mallo(imro)%rule_typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_module.f90#L59), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L51)).

Character string (`len=25`, default `""`) intended to identify the allocation rule type.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
