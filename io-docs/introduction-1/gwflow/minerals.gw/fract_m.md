---
description: "Fraction of each mineral in the cell"
---

# fract(m)

**Code reference:** `gwsol_minl_state(i)%fract(m)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L524), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1740)).

Fraction of the cell occupied by each salt mineral, one value per mineral, for an unstructured grid ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1737-L1741)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* The mineral reaction routine is empty in this source.
