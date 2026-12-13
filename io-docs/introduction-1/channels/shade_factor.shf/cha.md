---
description: "Channel (reach) identifier for the shading entry"
---

# cha

**Code reference:** `shf_db(idlsu)%cha` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1202)).

This integer identifies the specific channel reach (`ich`). It is matched alongside `jday` in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L391) (read by [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/shade_factor_read.f90#L50)). Because `w_temp(0)%sf_on` remains `0`, source reading indicates this lookup is not reached at `9ad57fee`.
