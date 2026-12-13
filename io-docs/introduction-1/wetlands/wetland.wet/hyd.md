---
description: Pointer to the wetland hydrology file
---

# hyd

**Code reference:** `wet_dat_c(ires)%hyd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L8)).

The pointer to the wetland hydrology file is a foreign key referencing [name](../hydrology.wet/name.md) in [**hydrology.wet**](../hydrology.wet/).

The literal value `paddy` activates special rice-paddy behavior. SWAT+ routes outflow through the paddy weir-release routine instead of the standard wetland decision-table release, and maintains flat ponding across 100% of the HRU area, bypassing the dynamic depth-area curve.
