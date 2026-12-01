---
description: "Depth to the bottom of the layer"
---

# soil_depth

**Code reference:** `soil(j)%phys(ly)%d` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_module.f90#L35), [output truncation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L83-L110)).

Cumulative depth from the soil surface to the bottom of the model layer. The writer truncates this value with `int(...)` to a whole millimetre. Soil initialization can add a 10 mm surface layer, apply custom boundaries from `soil_lyr_depths.sol`, or split a layer for a septic biozone. [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** mm.

[Back to the output table](README.md).
