---
description: "Allocation rule type for the manure allocation object (read but not used in dev 9ad57fee)"
---

# rule\_typ

**Code reference:** `mallo(imro)%rule_typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_module.f90#L59), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_read.f90#L51)).

Character string (`len=25`, default `""`) intended to identify the allocation rule type.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
