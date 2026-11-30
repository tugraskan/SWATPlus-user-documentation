---
description: "Soil clay content"
---

# clay

**Code reference:** `soil(j)%phys(ly)%clay` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_module.f90#L40)).

Clay content of the model layer. Custom layering averages input values across the depth interval, matching soil tests can replace them before initialization, and tillage or biological mixing can redistribute clay across mixed layers during the simulation ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_newtillmix_cswat1.f90#L233), [`mgt_biomix`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_biomix.f90#L294)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** percent.

[Back to the output table](README.md).
