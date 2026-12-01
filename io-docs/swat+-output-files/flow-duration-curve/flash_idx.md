---
description: "Flashiness index"
---

# flash_idx

**Code reference:** `ob(icmd)%flash_idx%index` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L326-L332)).

On each day, [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L413-L419) adds the signed difference between current and previous daily outflow volume (`ob(icmd)%hd(1)%flo - ob(icmd)%flash_idx%q_prev`) without taking an absolute value. With `q_prev` initialized to `0.`, those signed differences telescope to the last included day's outflow (apart from single-precision floating-point rounding). Because `flow_dur_curve` writes the report before the final day's accumulator update on `time%end_sim == 1`, the final day $N$ is excluded from both sums ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/flow_dur_curve.f90#L140-L146)):

$$
I_{\text{flash}} = \frac{\sum_{i=1}^{N-1} (V_{i} - V_{i-1})}{\sum_{i=1}^{N-1} V_{i}} = \frac{V_{N-1}}{\sum_{i=1}^{N-1} V_{i}} \quad \text{when } \sum_{i=1}^{N-1} V_{i} > 10^{-6}\text{ m}^3
$$

where $I_{\text{flash}}$ is `ob(icmd)%flash_idx%index` (dimensionless), $N$ is the total number of simulated days, $V_{i}$ is daily outflow volume `ob(icmd)%hd(1)%flo` on day $i$ ($\text{m}^3/\text{d}$), and $V_{0} = 0$. When $\sum_{i=1}^{N-1} V_{i} \le 10^{-6}\text{ m}^3$, `flash_idx` remains `0.`.

This field has no physical unit in the output table.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
