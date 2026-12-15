---
description: "Manure right designation, either sr for senior or jr for junior right (read but not used in dev 5d5a7a53)"
---

# right

**Code reference:** `mallo(imro)%trn(i)%right` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_module.f90#L47), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L95)).

Character string (`len=2`, default `""`) intended to designate senior (`sr`) or junior (`jr`) manure priority rights.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
