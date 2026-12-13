---
description: "Fraction of incoming shortwave radiation blocked by shading"
---

# value

**Code reference:** `shf_db(idlsu)%value` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1203)).

The solar-radiation term in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L402) uses $1 - \text{ssff}$, so `0` means no shading and `1` means full shading. When active (`w_temp(0)%sf_on == 1`), the first row matching day of year and channel in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L386-L396) is used; day `366` uses `0.5`. Because `w_temp(0)%sf_on` remains `0` at `9ad57fee`, source reading indicates `shf_db%value` is not reached on this path.
