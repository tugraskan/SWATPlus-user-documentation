---
description: Chemical form (read but not used in dev 9ad57fee)
---

# chem\_form

**Code reference:** `chemapp_db(ichemapp)%form` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_operations_module.f90#L99), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_read_chemapp.f90#L45)).

Character string (`len=40`, default `" "`) intended to identify the physical form of the applied chemical (such as `solid` or `liquid`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
