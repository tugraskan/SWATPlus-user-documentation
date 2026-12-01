---
description: "Simulation-wide minimum daily outflow"
---

# min

**Code reference:** `ob(icmd)%fdc%p_md%min` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L299)).

Simulation-wide minimum daily outflow across all `time%nbyr` years (including `nyskip` warm-up years). At the end of each year, `yr(time%yrs)%min` records the tail of the descending daily linked list (`fdc_ll(mle)%val`); at `time%end_sim == 1`, `p_md%min` takes `amin1` across all years (starting from struct default `1.e10`) and divides by `86400.` to convert from $\text{m}^3/\text{d}$ to $\text{m}^3/\text{s}$ ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L63-L65), [across-year minimum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L109), [conversion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L138)). Unlike `p.1`–`p99`, `min` is the absolute extreme rather than an across-year median.

**Unit:** m3/s.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
