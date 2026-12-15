---
description: "Temperature adjustment factor for selenite degradation"
---

# theta\_seo3

**Code reference:** `res_cs_data(ires)%theta_seo3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_module.f90#L48)).

Dimensionless Arrhenius temperature adjustment factor for selenite degradation (Fortran struct default: `1.08`). SWAT+ passes it to [`theta.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/theta.f90#L17) from [`res_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs.f90#L105) and [`wet_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_cs.f90#L108):

$$k_{\text{react}} = k_{20} \, \theta^{(T - 20)}$$

where $k_{20}$ is [k\_seo3](k_seo3.md) (`1/day`), $\theta$ is `theta_seo3`, and $T$ is daily average air temperature (`deg C`).
