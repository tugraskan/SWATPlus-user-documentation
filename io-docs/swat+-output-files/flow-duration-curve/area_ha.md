---
description: "Contributing area"
---

# area_ha

**Code reference:** `ob(icmd)%area_ha` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L343)).

Channel object drainage area read from column 4 of `chandeg.con` into `ob(icmd)%area_ha` ([`hyd_read_connect.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_read_connect.f90#L220-L221)). In active SWAT+ `dev` (`aa4179fe`), `flow_dur_curve` prints `area_ha` directly as metadata without normalizing any flow statistic by area (the depth-normalization statements are commented out in [`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L145-L155)).

**Unit:** ha.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
