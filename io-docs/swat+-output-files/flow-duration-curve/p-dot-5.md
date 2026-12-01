---
description: "Flow at nominal .5% exceedance, aggregated from annual curves"
---

# p.5

**Code reference:** `ob(icmd)%fdc%p_md%p(2)` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L302)).

The printed heading `p.5` is associated with nominal .5% exceedance. The annual curve selects ranked day 2 from flows sorted in descending order, using the [fixed rank table](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L307-L309). The writer takes the median of the annual values at this rank and divides by 86,400 to convert from m³/d to m³/s ([median and conversion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L74-L136)). See the [table notes on partial years](README.md).

**Unit:** m3/s.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
