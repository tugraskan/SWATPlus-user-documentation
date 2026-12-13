---
description: "Soil albedo"
---

# alb

**Code reference:** `soil(j)%ly(ly)%alb` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_module.f90#L12)).

Layer moist soil albedo carried into the model profile. The initialization floor of `0.1` applies to the separate profile scalar `sol(isol)%s%alb` rather than the layer array ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_phys_init.f90#L51)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** fraction.

[Back to the output table](README.md).
