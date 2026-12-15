---
description: Pointer to the pesticide initialization file
---

# pest

**Code reference:** `sol_plt_ini(ii)%pestc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_module.f90#L132)).

Foreign key referencing [name](../pest_hru.ini/name.md) in [**pest\_hru.ini**](../pest_hru.ini/). During setup, [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L95-L96) resolves `pestc` into `sol_plt_ini(isp_ini)%pest`, which [`pesticide_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_init.f90#L57) uses to initialize HRU soil and plant pesticide pools.
