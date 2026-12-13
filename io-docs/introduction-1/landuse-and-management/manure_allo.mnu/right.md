---
description: "Manure right designation, either sr for senior or jr for junior right (read but not used in dev 9ad57fee)"
---

# right

**Code reference:** `mallo(imro)%trn(i)%right` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_module.f90#L47), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_read.f90#L95)).

Character string (`len=2`, default `""`) intended to designate senior (`sr`) or junior (`jr`) manure priority rights.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
