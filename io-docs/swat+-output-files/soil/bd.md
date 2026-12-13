---
description: "Bulk density"
---

# bd

**Code reference:** `soil(j)%phys(ly)%bd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_module.f90#L37), [clamping](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_phys_init.f90#L76-L77)).

Bulk density of the model layer. During physical initialization, values at or below `1.e-6` are set to `1.3` Mg/m³ and values above `2.0` are capped at `2.0` Mg/m³. Bulk density is not updated during tillage or biological mixing in standard runs ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_newtillmix_cswat1.f90#L242)). [Model layer initialization](README.md#how-the-model-builds-the-printed-layers)

**Unit:** Mg/m3.

[Back to the output table](README.md).
