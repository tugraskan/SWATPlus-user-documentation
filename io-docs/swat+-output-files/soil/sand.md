---
description: "Soil sand content"
---

# sand

**Code reference:** `soil(j)%phys(ly)%sand` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_module.f90#L42)).

Sand content of the model layer. Custom layering averages input values across the depth interval, matching soil tests can replace them before initialization, sub-daily simulations recalculate layer-1 sand as `100 - clay - silt` ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_phys_init.f90#L178-L180)), and tillage or biological mixing can redistribute sand across mixed layers during the simulation ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_newtillmix_cswat1.f90#L237), [`mgt_biomix`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_biomix.f90#L298)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** percent.

[Back to the output table](README.md).
