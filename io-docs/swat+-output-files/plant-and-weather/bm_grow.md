---
description: "Plant biomass growth (period daily mean)"
---

# bm_grow

**Code reference:** `hpw_d(j)%bm_grow` accumulates `pl_mass_up%m` ([growth assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_biomass_gro.f90#L146)), after a daily reset ([reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_grow.f90#L24)).

Daily plant biomass growth in full HRUs. For longer periods the plant/weather averaging operator divides the accumulated growth by the number of reporting days; these values are period daily means rather than total growth over the whole month or year ([averaging](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L1354-L1383)). HRU-LTE does not populate `bm_grow` and leaves it at its zero default ([HRU-LTE assignments](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L403-L424)).

**Unit:** kg/ha.

[Back to the plant and weather schema](plant-weather-output.md).
