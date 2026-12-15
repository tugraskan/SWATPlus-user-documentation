---
description: Minimum LAI during dormant period
---

# lai\_min

**Code reference:** `pldb(ic)%alai_min` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L75)).

**Current use:** the floor that leaf area falls to during perennial leaf drop ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_leaf_senes.f90#L44-L53)). Since `d0bd1f9` on SWAT+ dev, leaf area is also capped at `lai_min` when a `perennial` enters dormancy, which matters only if leaf drop had not finished ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_dormant.f90#L32-L50)).

This variable pertains to perennials and trees only. It is not used for other types of plants.

Please see the explanation given for parameter [lai\_pot](untitled-15.md) to obtain additional information about this parameter and methods used to measure it.
