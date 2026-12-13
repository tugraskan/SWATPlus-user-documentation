---
description: "Numeric identifier (num) of a land use group"
---

# num

**Code reference:** `lum_grp%num` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/landuse_data_module.f90#L45), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L75)).

Number of land-use groups stored on `lum_grp%num` (`integer`, dimensionless, default `0`). [`hru_lum_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lum_init.f90#L24) uses `lum_grp%num` as the loop bound when matching HRU land-use group names, but because [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`9ad57fee`), `lum_grp%num` remains at its default value `0`.
