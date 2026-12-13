---
description: Application operation type (read but not used in dev 9ad57fee)
---

# app\_typ

**Code reference:** `chemapp_db(ichemapp)%op_typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_operations_module.f90#L100), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_read_chemapp.f90#L45)).

Character string (`len=40`, default `" "`) intended to specify the application method (such as `spread`, `spray`, `inject`, or `direct`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
