---
description: "Water temperature"
---

# temp

**Code reference:** `osrc_om(iom_osrc)%temp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L51), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/om_osrc_read.f90#L43)).

Water temperature (`deg C`; Fortran struct default: `0.`). On SWAT+ dev the withdrawal copies the record `osrc_om(j)`, including this temperature, which is not converted ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_withdraw.f90#L53-L57)). `j` is the outside-source object number from [point_of_diver.wro](../point_of_diver.wro/README.md). (SWAT+ main reset the record first, so this value was not used.)
