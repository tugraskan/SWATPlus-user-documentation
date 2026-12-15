---
description: Plant population (read but not used in dev 5d5a7a53)
---

# plnt\_pop

**Code reference:** `pcomdb(icom)%pl(iplt)%pop` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L133), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/readpcom.f90#L70)).

Real value (default `0.0`) intended to specify initial plant population. Although [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L332-L337) checks `pcom(j)%plcur(ipl)%pop_com`, that field is never populated from `pcomdb(icom)%pl(iplt)%pop`.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
