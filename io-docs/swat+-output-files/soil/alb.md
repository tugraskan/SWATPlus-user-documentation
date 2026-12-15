---
description: "Soil albedo"
---

# alb

**Code reference:** `soil(j)%ly(ly)%alb` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_module.f90#L12)).

Layer moist soil albedo carried into the model profile. The initialization floor of `0.1` applies to the separate profile scalar `sol(isol)%s%alb` rather than the layer array ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_phys_init.f90#L51)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** fraction.

[Back to the output table](README.md).
