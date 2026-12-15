---
description: "Object or property identifier"
---

# props

**Code reference:** `ob(icmd)%props` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L348)).

Integer channel property pointer read from column 8 of `chandeg.con` ([`hyd_read_connect.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_read_connect.f90#L220-L221)), which indexes the channel database record in `chandeg.dat` / `channel-lte.cha` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_hydsed_init.f90#L70-L72)). `flow_duration_curve.out` prints `ob(icmd)%props` directly rather than `ob(icmd)%name` or `ob(icmd)%gis_id` ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/flow_dur_curve.f90#L145)).

This field has no physical unit in the output table.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
