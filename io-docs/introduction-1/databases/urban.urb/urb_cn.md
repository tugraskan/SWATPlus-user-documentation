---
description: Moisture-condition-II curve-number input for impervious urban areas (currently not used)
---

# urb\_cn

**Code reference:** `urbdb(iu)%urbcn2` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/urban_data_module.f90#L16)).

Moisture-condition-II curve-number input for impervious urban areas.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations.)* Daily curve-number runoff uses a fixed impervious curve number of 98 ([`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sq_daycn.f90#L45)).
