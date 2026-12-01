---
description: "Equal-weight mean of annual values calculated with an extra day in the divisor"
---

# mean

**Code reference:** `ob(icmd)%fdc%p_md%mean` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L301)).

The annual calculation sums `time%day` daily outflow volumes and divides by the post-loop Fortran counter `iday = time%day + 1`, giving an `N + 1` divisor. At simulation end, the writer averages all `time%nbyr` annual means with equal weight (including warm-up years and any partial final year) and divides by `86400.` to convert from $\text{m}^3/\text{d}$ to $\text{m}^3/\text{s}$ ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L58-L61), [across-year average](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L105-L111), [conversion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L135)):

$$
Q_{\text{mean}} = \frac{1}{86400 \, N_{\text{byr}}} \sum_{y=1}^{N_{\text{byr}}} \left( \frac{1}{D_{y} + 1} \sum_{d=1}^{D_{y}} V_{y,d} \right)
$$

where $Q_{\text{mean}}$ is the reported `mean` ($\text{m}^3/\text{s}$), $N_{\text{byr}}$ is `time%nbyr`, $D_{y}$ is the ending Julian day `time%day` of year $y$, and $V_{y,d}$ is daily outflow volume `ob(icmd)%hd(1)%flo` ($\text{m}^3/\text{d}$).

**Unit:** m3/s.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
