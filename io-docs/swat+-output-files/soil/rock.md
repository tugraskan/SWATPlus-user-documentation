---
description: "Soil rock fragment content"
---

# rock

**Code reference:** `soil(j)%phys(ly)%rock` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_module.f90#L43), [cap](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_phys_init.f90#L80)).

Rock fragment content of the model layer. Soil physical initialization caps this value at `98%`, and tillage operations can redistribute rock fragments across mixed layers during the simulation ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_newtillmix_cswat1.f90#L239)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** percent.

[Back to the output table](README.md).
