---
description: "Leaf area index (read but not used in dev 5d5a7a53)"
---

# lai

**Code reference:** `transpl(ic)%lai` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L148), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_transplant_read.f90#L43)).

Initial leaf area index (`m^2/m^2`, struct default `0.0`). The assignment to `pcom(j)%plg(ipl)%lai` in [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_transplant.f90#L31) is commented out.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
