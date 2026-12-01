---
description: "Average depth from ground surface to the water table"
---

# wt_depth

**Code reference:** `depth_wt_avg` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L577); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L666-L674)).

The arithmetic mean of ground-surface elevation minus groundwater head across active cells (`gw_state%stat == 1`), not weighted by cell area:

$$\overline{d}_{\text{wt}} = \frac{1}{N_{\text{act}}} \sum_{i:\,\text{stat}(i)=1} \left(z_{\text{elev},i} - h_i\right)$$

where $\overline{d}_{\text{wt}}$ is `wt_depth` (`m`), $N_{\text{act}}$ is the number of active cells (`stat = 1`), $z_{\text{elev},i}$ is cell ground-surface elevation (`m`), and $h_i$ is cell groundwater head (`m`). Note that [`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L674) does not guard against $N_{\text{act}} = 0$.

**Unit:** m.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
