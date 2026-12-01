---
description: "Simulation-wide maximum daily outflow"
---

# max

**Code reference:** `ob(icmd)%fdc%p_md%max` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L300)).

Simulation-wide maximum daily outflow across all `time%nbyr` years (including `nyskip` warm-up years). At the end of each year, `yr(time%yrs)%max` records the head of the descending daily linked list (`fdc_ll(mfe)%val`); at `time%end_sim == 1`, `p_md%max` takes the maximum across all years (starting from struct default `0.`) and divides by `86400.` to convert from $\text{m}^3/\text{d}$ to $\text{m}^3/\text{s}$ ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L62-L64), [across-year maximum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L108), [conversion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L137)). Unlike `p.1`–`p99`, `max` is the absolute extreme rather than an across-year median.

**Unit:** m3/s.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
