---
description: Median particle diameter of main channel (read but not used in dev 5d5a7a53)
---

# cha\_d50

**Code reference:** `bsn_prm%ch_d50` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L130), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_prm.f90#L24)).

Median bed-particle diameter of the main channel (`mm`, struct and runtime fallback default `0.0` when `< 1.e-6` in [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_prm_default.f90#L50)).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
