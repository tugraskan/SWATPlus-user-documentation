---
description: "Saturation-excess groundwater flow to channels (1 = on)"
---

# satx

**Code reference:** `gw_satx_flag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L234), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L243)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on, groundwater above the ground surface leaves the cell as surface flow and is added to the channel's inflow for the day (`ht1`) before routing ([`gwflow_satexcess.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_satexcess.f90#L44-L57)):

$$V = A \, (h - z) \, S_{y} \quad \text{when} \; h > z$$

where $A$ is the cell area (m²), $h$ the head, $z$ the ground elevation (m) and $S_{y}$ the specific yield. The water goes to the channel of the channel cell nearest to the cell centroid ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L884-L905)).
