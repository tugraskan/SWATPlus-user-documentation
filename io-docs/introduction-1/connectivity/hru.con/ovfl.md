---
description: Intended overbank-flooding pointer (printed in connectivity output)
---

# ovfl

**Code reference:** `ob(i)%props2` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L352)).

Intended overbank-flooding pointer. This HRU connectivity value does not control HRU flooding calculations in SWAT+ dev (`9ad57fee`), but it is printed as `props2` in connectivity output when `hydcon` is enabled. For chandeg.con, the value is [copied to a variable](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L378) that no calculation reads.

**Current use:** [connectivity output](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hyd_connect_out.f90#L19).
