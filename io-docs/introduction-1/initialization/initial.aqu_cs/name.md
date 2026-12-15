---
description: "Record name"
---

# name

**Code reference:** `aqu_init_dat_c_cs(iaqu)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L87)).

Name of the aquifer constituent initialization record, read in [`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init_cs.f90#L63). It is matched against [init](../../aquifers/aquifer.aqu/aqu_ini.md) (`aqudb(iaqdb)%aqu_ini`, the aquifer's own record) in [**aquifer.aqu**](../../aquifers/aquifer.aqu/) for `pest` ([`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init_cs.f90#L82)) and `path` ([`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init_cs.f90#L99)), whereas `salt` and `cs` index `aqu_init_dat_c_cs(iaq)` positionally by aquifer index `iaq` ([`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init_cs.f90#L115), [`#L133`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init_cs.f90#L134)).
