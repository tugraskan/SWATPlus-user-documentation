---
description: "Floodplain area in the cell, m²"
---

# gw_fp_area

**Code reference:** `gw_fp_area(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L306), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1178)).

Area of the floodplain inside the cell, in m², entering the floodplain exchange calculation:

$$Q = \pm K \, A$$

where $Q$ is the floodplain exchange flow ($\text{m}^3/\text{day}$), $K$ is [gw_fp_K](gw_fp_k.md) (`m/day`), and $A$ is `gw_fp_area` ($\text{m}^2$).

A value larger than the cell area is reduced to the cell area ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1182-L1185)).
