---
description: "Settling velocity for selenite"
---

# v\_seo3

**Code reference:** `res_cs_data(ires)%v_seo3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_module.f90#L42)).

Settling velocity for selenite (`m/day`; Fortran struct default: `0.001`). Daily settling mass is computed in [`res_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs.f90#L89-L93) for reservoirs and [`wet_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_cs.f90#L92-L96) for wetlands (capped at available mass):

$$M_{\text{settle}} = \frac{C_{\text{beg}}}{1000} \cdot v_{\text{settle}} \cdot (10000 \, A)$$

where $M_{\text{settle}}$ is daily settling mass (kg/day), $C_{\text{beg}}$ is beginning-of-day selenite concentration (`g/m3`), $v_{\text{settle}}$ is `v_seo3` (`m/day`), and $A$ is water-body surface area (ha).
