---
description: "Pond surface area, m²"
---

# area

**Code reference:** `gw_pond_info(i)%area` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L400), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2076)).

Surface area of the pond, in m². Rain and evaporation are applied over it ([`gwflow_pond.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pond.f90#L228-L234)):

$$V_{\text{rain}} = \frac{P}{1000} \, A, \qquad V_{\text{evap}} = c \, \frac{E_{p}}{1000} \, A$$

where $P$ and $E_{p}$ are the day's precipitation and PET (mm) and $c$ is [evap_co](evap_co.md). Seepage uses the connection areas in `pond_cell.gw`, not this area.
