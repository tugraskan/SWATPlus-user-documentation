---
description: Chemical form (read but not used in dev 5d5a7a53)
---

# chem\_form

**Code reference:** `chemapp_db(ichemapp)%form` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L99), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_read_chemapp.f90#L45)).

Character string (`len=40`, default `" "`) intended to identify the physical form of the applied chemical (such as `solid` or `liquid`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
