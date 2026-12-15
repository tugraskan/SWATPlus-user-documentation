---
description: "Initial concentration of boron"
---

# c\_born

**Code reference:** `res_cs_data(ires)%c_born` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_module.f90#L52)).

Initial boron concentration in reservoir or wetland water (`g/m3`; Fortran struct default: `0.`). During initialization in [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_initial.f90#L158-L159) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L183-L187), SWAT+ converts concentration to initial mass:

$$M_{\text{cs}} = \frac{c}{1000} \cdot V$$

where $M_{\text{cs}}$ is initial boron mass (kg), $c$ is `c_born` (`g/m3`), and $V$ is initial water volume ($\text{m}^3$).
