---
description: "Soil pH"
---

# ph

**Code reference:** `soil(j)%ly(ly)%ph` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_module.f90#L11), [default](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_phys_init.f90#L84)).

Soil-layer pH. Initialization assigns `6.5` when the initialized property is at or below `1.e-6`. [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

This field has no physical unit in the output table.

[Back to the output table](README.md).
