---
description: Snowmelt factor near December 21
---

# melt\_min

**Code reference:** `snodb(isno)%meltmn` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_module.f90#L77)).

Seasonal melt coefficient $b_D$ near December 21. The built-in snow record uses 0.5 mm water equivalent per day per °C. Use with [melt_max](melt_max.md).

The seasonal factor in [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sq_snom.f90#L63-L67) is:

$$b(d) = \frac{b_J + b_D}{2} + \sin\left(\frac{d - 81}{58.09}\right) \frac{b_J - b_D}{2}$$

where $b(d)$ is the seasonal melt factor (mm water equivalent per day per °C), $b_J$ is [melt\_max](melt_max.md) (mm water equivalent per day per °C), $b_D$ is `melt_min` (mm water equivalent per day per °C), and $d$ is day of year. The equation uses the same calendar phase in both hemispheres.
