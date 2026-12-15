---
description: "Mass fraction of the manure that is water"
---

# frac_water

**Code reference:** `manure_om(it)%frac_water` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/fertilizer_data_module.f90#L38)).

Water fraction $w$ of the wet manure. The application amount $m$ (kg/ha) is treated as solids, and water is added to the soil on top of it ([`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_manure.f90#L67-L82)):

$$W = \frac{m}{1 - w} - m$$

where $W$ is added water (`kg/ha`, equivalent to `0.0001 mm` per `kg/ha`), $m$ is the applied dry solids mass (`kg/ha`), and $w$ is `frac_water` (dimensionless fraction). Do not enter 1.
