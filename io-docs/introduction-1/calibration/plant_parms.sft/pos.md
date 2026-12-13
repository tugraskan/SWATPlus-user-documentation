---
description: Upper iteration limit for a plant soft-calibration parameter.
---

# pos

**Code reference:** `pl_prms(i)%prm(ilum)%pos` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L159), [clamp](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_plant.f90#L125-L497)).

Upper limit (real, struct default `0.`) constraining upward parameter steps during plant-growth soft calibration in [`calsoft_plant.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_plant.f90#L125-L497). When the updated calibration value reaches or exceeds `pos`, it is clamped to `pos`.
