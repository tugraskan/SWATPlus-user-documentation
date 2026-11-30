---
description: "Soil silt content"
---

# silt

**Code reference:** `soil(j)%phys(ly)%silt` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_module.f90#L41)).

Silt content of the model layer. Custom layering averages input values across the depth interval, matching soil tests can replace them before initialization, and tillage or biological mixing can redistribute silt across mixed layers during the simulation ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_newtillmix_cswat1.f90#L235), [`mgt_biomix`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_biomix.f90#L296)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** percent.

[Back to the output table](README.md).
