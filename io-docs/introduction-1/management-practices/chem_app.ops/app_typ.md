---
description: Application operation type (read but not used in dev 5d5a7a53)
---

# app\_typ

**Code reference:** `chemapp_db(ichemapp)%op_typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L100), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_read_chemapp.f90#L45)).

Character string (`len=40`, default `" "`) intended to specify the application method (such as `spread`, `spray`, `inject`, or `direct`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
