---
description: Years to maturity
---

# yrs\_mat

**Code reference:** `pldb(ic)%mat_yrs` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L77)).

Enter a whole number: a decimal point stops the run (see the layout note on [plants.plt](README.md)). **Current use:** values below 1 are set to 1 ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L109)). Perennials (and, on SWAT+ dev, herbaceous perennials) gain one year of maturity at each year end up to this value ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L349-L352)).

This variable pertains to trees only. It is not used for other types of plants.
