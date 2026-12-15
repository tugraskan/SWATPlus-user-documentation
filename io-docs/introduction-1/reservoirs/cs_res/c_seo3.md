---
description: "Initial concentration of selenite"
---

# c\_seo3

**Code reference:** `res_cs_data(ires)%c_seo3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_module.f90#L51)).

Initial selenite concentration in reservoir or wetland water (`g/m3`; Fortran struct default: `0.`). During initialization in [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_initial.f90#L155-L156) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L182-L186), SWAT+ converts concentration to initial mass:

$$M_{\text{cs}} = \frac{c}{1000} \cdot V$$

where $M_{\text{cs}}$ is initial selenite mass (kg), $c$ is `c_seo3` (`g/m3`), and $V$ is initial water volume ($\text{m}^3$).
