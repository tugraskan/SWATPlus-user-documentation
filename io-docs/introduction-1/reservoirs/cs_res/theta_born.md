---
description: "Temperature adjustment factor for boron degradation"
---

# theta\_born

**Code reference:** `res_cs_data(ires)%theta_born` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_cs_module.f90#L49)).

Dimensionless Arrhenius temperature adjustment factor for boron degradation (Fortran struct default: `1.08`). SWAT+ passes it to [`theta.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/theta.f90#L17) from [`res_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_cs.f90#L107) and [`wet_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wet_cs.f90#L110):

$$k_{\text{react}} = k_{20} \, \theta^{(T - 20)}$$

where $k_{20}$ is [k\_born](k_born.md) (`1/day`), $\theta$ is `theta_born`, and $T$ is daily average air temperature (`deg C`).
