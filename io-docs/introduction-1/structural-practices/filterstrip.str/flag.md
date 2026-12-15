---
description: On/off flag for vegetative filter strip
---

# flag

**Code reference:** `filtstrip_db(ifiltop)%vfsi` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L32)).

Enter 0 to deactivate the filter strip or any positive value to activate it. The value is copied directly to the HRU and checked at runtime ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L608)): when `vfsi > 0`, the filter-strip removal calculations are applied to the HRU's surface loads.
