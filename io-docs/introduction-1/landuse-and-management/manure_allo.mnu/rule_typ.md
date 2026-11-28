---
description: "Allocation rule type for the manure allocation object (read but not used in main 6f515368 and dev aa4179fe)"
---

# rule\_typ

**Code reference:** `mallo(imro)%rule_typ` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_allocation_module.f90#L59), [read](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_allocation_read.f90#L51)).

Character string (`len=25`, default `""`) intended to identify the allocation rule type.

*(Note: In SWAT+ main (6f515368) and dev (aa4179fe), this column is parsed into memory but is not used in simulation calculations).*
