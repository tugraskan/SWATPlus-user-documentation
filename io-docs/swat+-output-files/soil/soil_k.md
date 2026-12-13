---
description: "Saturated hydraulic conductivity"
---

# soil_k

**Code reference:** `soil(j)%phys(ly)%k` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_module.f90#L38), [defaults](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_phys_init.f90#L57-L74)).

Saturated hydraulic conductivity of the model layer. If the input is nonpositive, initialization assigns `50`, `20`, `5`, or `2` mm/h for hydrologic groups `A`, `B`, `C`, and `D`, respectively, or `10` mm/h for any other group. [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** mm/h.

[Back to the output table](README.md).
